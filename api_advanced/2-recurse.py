#!/usr/bin/python3
"""Module for task 2"""
import requests


def recurse(subreddit, hot_list=[], after=None):
    """Recursive function that returns a list of all hot post titles"""
    url = "https://www.reddit.com/r/{}/hot.json".format(subreddit)
    headers = {"User-Agent": "linux:registration.details:v1.0.0 (by /u/me)"}
    params = {"after": after}
    
    response = requests.get(url, headers=headers, params=params,
                            allow_redirects=False)
    
    if response.status_code != 200:
        return None
    
    data = response.json().get("data")
    after = data.get("after")
    children = data.get("children")
    
    for post in children:
        hot_list.append(post.get("data").get("title"))
        
    if after is not None:
        return recurse(subreddit, hot_list, after)
    return hot_list
