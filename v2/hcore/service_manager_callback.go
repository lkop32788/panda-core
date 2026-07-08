package hcore

import (
	"github.com/lkop32788/panda-core/v2/service_manager"
	"github.com/sagernet/sing-box/adapter"
)

type pandaMainServiceManager struct{}

var _ adapter.LifecycleService = (*pandaMainServiceManager)(nil)

func (h *pandaMainServiceManager) Name() string { return "pandaMainServiceManager" }
func (h *pandaMainServiceManager) Start(stage adapter.StartStage) error {
	if stage == adapter.StartStateStarted {
		return service_manager.OnMainServiceStart()
	}
	return nil
}

func (h *pandaMainServiceManager) Close() error {
	return service_manager.OnMainServiceClose()
}
