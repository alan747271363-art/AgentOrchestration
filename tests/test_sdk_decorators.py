import pytest

from src.sdk.decorators import agent


class TestSdkDecorators:
    def test_agent_with_default_version(self):
        @agent("default-agent")
        class DefaultAgent:
            pass

        assert DefaultAgent.__agent_config__["version"] == "1.0.0"

    @pytest.mark.parametrize(
        "version",
        ["1.0.0", "0.2.3", "1.2.3-rc.1", "1.2.3+build.5", "1.2.3-rc.1+build.5"],
    )
    def test_agent_with_valid_version(self, version: str):
        @agent("valid-agent", version=version)
        class ValidAgent:
            pass

        assert ValidAgent.__agent_config__["version"] == version

    @pytest.mark.parametrize(
        "version",
        [
            None,
            1.2,
            "",
            "1",
            "1.0",
            "1.0.0.0",
            "1.a.0",
            "v1.2.3",
            "01.2.3",
            "1..3",
            "1.2.",
        ],
    )
    def test_agent_with_invalid_version(self, version):
        with pytest.raises(ValueError, match="Invalid version format"):
            @agent("invalid-agent", version=version)  # noqa: F841
            class InvalidAgent:
                pass
