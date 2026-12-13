+++
title = "{{ replace (substr .File.ContentBaseName 11) "-" " " | title }}"
date = {{ dateFormat "2006-01-02" .Date }}
projects = ["gatbox"]  # keys from data/projects.toml, at least one
modules = []           # keys from data/modules.toml, of the projects above
repairs = []           # repair entries this touches, by path: "repairs/<slug>"
+++
