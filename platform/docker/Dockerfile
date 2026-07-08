FROM alpine:latest
ENV CONFIG='https://raw.githubusercontent.com/ircfspace/warpsub/main/export/warp#WARP%20(IRCF)'
ENV VERSION=v4.1.0
WORKDIR /panda
RUN apk add  curl tar gzip libc6-compat # iptables ip6tables

RUN echo "architecture: $(apk --print-arch)" && \    
    case "$(apk --print-arch)" in \
            x86_64) ARCH=amd64 ;; \
            i386|x86) ARCH=386 ;; \
            aarch64) ARCH=arm64 ;; \
            armv7) ARCH=armv7 ;; \
            armv6|armhf) ARCH=armv6 ;; \
            armv5) ARCH=armv5 ;; \
            s390x) ARCH=s390x ;; \
            *) echo "Unsupported architecture: $(apk --print-arch) $(uname -m)" && exit 1 ;; \
        esac && \
        echo "Downloading https://github.com/lkop32788/panda-core/releases/download/${VERSION}/panda-core-linux-$ARCH.tar.gz" && \
        curl -L -o panda-core.tar.gz https://github.com/lkop32788/panda-core/releases/download/${VERSION}/panda-core-linux-$ARCH.tar.gz && \
        tar -xzf panda-core.tar.gz && rm panda-core.tar.gz
COPY panda.sh .
RUN chmod +x panda.sh

EXPOSE 12334
EXPOSE 12335
EXPOSE 16756
EXPOSE 12335
EXPOSE 12337


ENTRYPOINT [ "/panda/panda.sh" ]
