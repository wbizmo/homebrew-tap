class Toolip < Formula
  desc "Local developer security and dependency scanner"
  homepage "https://github.com/wbizmo/toolip"
  license "PolyForm-Noncommercial-1.0.0"
  on_macos do
    on_intel do
      url "https://github.com/wbizmo/toolip/releases/download/v3.2.1/toolip-3.2.1-darwin-x64.tar.gz"
      sha256 "be86cb3b7354417ab7ae6913509c970b9a8dd750be411daaa93ac58588e97bb8"
    end
    on_arm do
      url "https://github.com/wbizmo/toolip/releases/download/v3.2.1/toolip-3.2.1-darwin-arm64.tar.gz"
      sha256 "893894a747c7ad19d2d92940915931e078140790954c4253e04ec1de6637f56d"
    end
  end
  on_linux do
    on_intel do
      url "https://github.com/wbizmo/toolip/releases/download/v3.2.1/toolip-3.2.1-linux-x64.tar.gz"
      sha256 "1242eeceed908f60075433904ce6bb57ba6c2c13c78f1d90932e1e625b51a283"
    end
    on_arm do
      url "https://github.com/wbizmo/toolip/releases/download/v3.2.1/toolip-3.2.1-linux-arm64.tar.gz"
      sha256 "ac44fd41c17230b2dd11cd26fdc6265a71d671d3728051d2ba5a31e596c19c90"
    end
  end
  def install
    libexec.install Dir["*"]
    (bin/"toolip").write_env_script libexec/"toolip", NODE_OPTIONS: "", NODE_PATH: ""
  end
  test do
    assert_match version.to_s, shell_output("#{bin}/toolip --version")
    system bin/"toolip", "self-test"
  end
end
