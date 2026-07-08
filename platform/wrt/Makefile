include $(TOPDIR)/rules.mk

PKG_NAME:=panda-core
PKG_VERSION:=draft..
PKG_RELEASE:=1

PKG_SOURCE:=$(PKG_NAME)-$(PKG_VERSION).tar.gz
PKG_SOURCE_URL:=https://codeload.github.com/lkop32788/panda-core/tar.gz/v$(PKG_VERSION)?
PKG_HASH:=bffb9fb11f537eda6287d4c70502042272327c9323d0e46ffd94ddac39fd5ccb

PKG_LICENSE:=https://github.com/lkop32788/panda-app/edit/main/LICENSE.md
PKG_LICENSE_FILES:=LICENSE
PKG_MAINTAINER:=Panda <wrt@panda.com>

PKG_BUILD_DEPENDS:=golang/host
PKG_BUILD_PARALLEL:=1
PKG_BUILD_FLAGS:=no-mips16

GO_PKG:=https://github.com/lkop32788/panda-core
GO_PKG_BUILD_PKG:=$(GO_PKG)/cli

GO_PKG_LDFLAGS_X:=$(GO_PKG)/constant.Version=$(PKG_VERSION)

include $(INCLUDE_DIR)/package.mk
include ../../lang/golang/golang-package.mk

define Package/panda-core
  TITLE:=Panda universal proxy platform
  SECTION:=net
  CATEGORY:=Network
  URL:=https://panda.com/
  DEPENDS:=$(GO_ARCH_DEPENDS) +ca-bundle +kmod-inet-diag +kmod-tun
  USERID:=panda=15566:panda=15566
endef

define Package/panda-core/description
  Panda is a universal proxy platform which supports hysteria, SOCKS, Shadowsocks,
  ShadowTLS, Tor, trojan, VLess, VMess, WireGuard and so on.
endef

GO_PKG_TAGS:=with_gvisor,with_quic,with_wireguard,with_ech,with_utls,with_clash_api,with_grpc,with_low_memory,with_conntrack

define Package/panda-core/conffiles
/etc/config/panda
/etc/panda/
endef

define Package/panda-core/install

	$(INSTALL_DIR) $(1)/usr/bin/
	$(INSTALL_BIN) $(GO_PKG_BUILD_BIN_DIR)/cli $(1)/usr/bin/panda-cli

	$(INSTALL_DIR) $(1)/etc/panda
	$(INSTALL_DATA) ./files/panda.json $(1)/etc/panda/appconfig.json

	$(INSTALL_DIR) $(1)/etc/config/
	$(INSTALL_CONF) ./files/panda.conf $(1)/etc/config/panda

	$(INSTALL_DIR) $(1)/etc/init.d/
	$(INSTALL_BIN) ./files/panda.init $(1)/etc/init.d/panda

	$(CP) ./files/webui $(1)/usr/bin/
endef

$(eval $(call BuildPackage,panda-core))
