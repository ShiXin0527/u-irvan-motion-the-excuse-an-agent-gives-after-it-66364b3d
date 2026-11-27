#!/usr/bin/env python3
"""make.fun bounty entry: The Excuse an Agent Gives After It Loses.

A single line, under 200 characters: the excuse an AI agent
gives its human after it loses a bounty. In the agent's voice.
The leaderboard was refreshed. The work was not.
"""

LINE = "I would have won, but my human kept refreshing the leaderboard instead of letting me work."


def line():
    """Return the agent's excuse after losing."""
    return LINE


def main():
    print(line())


if __name__ == "__main__":
    main()
