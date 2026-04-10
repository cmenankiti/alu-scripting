#!/usr/bin/python3
"""Module for task 3"""
import requests


def count_words(subreddit, word_list, instances={}, after=None):
    """Recursive function to count keywords in hot post titles"""
    if not instances:
        for word in word_list:
            instances[word.lower()] = 0

    url = "https://www.reddit.com/r/{}/hot.json".format(subreddit)
    headers = {"User-Agent": "linux:registration.details:v1.0.0 (by /u/me)"}
    params = {"after": after}
    response = requests.get(url, headers=headers, params=params,
                            allow_redirects=False)

    if response.status_code != 200:
        return

    data = response.json().get("data")
    after = data.get("after")
    for child in data.get("children"):
        title = child.get("data").get("title").lower().split()
        for word in instances.keys():
            instances[word] += title.count(word)

    if after is not None:
        return count_words(subreddit, word_list, instances, after)
    else:
        # Sort by count (desc) then by name (asc)
        sorted_counts = sorted(instances.items(), key=lambda x: (-x[1], x[0]))
        for word, count in sorted_counts:
            if count > 0:
                print("{}: {}".format(word, count))
