#!/usr/bin/env python3
import sys
from pylint import run_pylint

if __name__ == "__main__":
    run_pylint(["-Q"])