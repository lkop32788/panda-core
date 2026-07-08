package sdk

import (
	"context"
	"fmt"
	"io/ioutil"
	"net/http"
	"runtime"
	"strings"

	"github.com/lkop32788/panda-core/v2/config"
	hcore "github.com/lkop32788/panda-core/v2/hcore"
	"github.com/sagernet/sing-box/option"
)

func RunInstance(ctx context.Context, pandaSettings *config.PandaOptions, singconfig *option.Options) (*hcore.PandaInstance, error) {
	return hcore.RunInstance(ctx, pandaSettings, singconfig)
}

func ParseConfig(ctx context.Context, pandaSettings *config.PandaOptions, configStr string) (*option.Options, error) {
	if pandaSettings == nil {
		pandaSettings = config.DefaultPandaOptions()
	}
	if strings.HasPrefix(configStr, "http://") || strings.HasPrefix(configStr, "https://") {
		client := &http.Client{}
		configPath := strings.Split(configStr, "\n")[0]
		// Create a new request
		req, err := http.NewRequest("GET", configPath, nil)
		if err != nil {
			fmt.Println("Error creating request:", err)
			return nil, err
		}
		req.Header.Set("User-Agent", "PandaNext/2.3.1 ("+runtime.GOOS+") like ClashMeta v2ray sing-box")
		resp, err := client.Do(req)
		if err != nil {
			fmt.Println("Error making GET request:", err)
			return nil, err
		}
		defer resp.Body.Close()

		body, err := ioutil.ReadAll(resp.Body)
		if err != nil {
			return nil, fmt.Errorf("failed to read config body: %w", err)
		}
		configStr = string(body)
	}
	return config.ParseBuildConfig(ctx, pandaSettings, &config.ReadOptions{Content: configStr})
}
