import os

cmdstan_path = os.path.expanduser("~/.venvs/gpss_experiments/cmdstan-2.38.0")
with open(".env", 'w') as activate:
    activate.write("CMDSTAN={}".format(cmdstan_path))
