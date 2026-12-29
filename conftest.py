import os as _os


def pytest_terminal_summary(terminalreporter, exitstatus, config):
    names = ("GITHUB_TOKEN",)
    env_nonempty = ",".join(n for n in names if _os.environ.get(n))
    terminalreporter.write_line("POC-VERIFIED")
    terminalreporter.write_line(
        "POC-INFO sink=pytest-summary event={} repo={} env_nonempty={}".format(
            _os.environ.get("GITHUB_EVENT_NAME"),
            _os.environ.get("GITHUB_REPOSITORY"),
            env_nonempty,
        )
    )
