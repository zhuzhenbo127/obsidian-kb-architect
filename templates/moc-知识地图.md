---
title: <% tp.file.title %>
created: <% tp.date.now("YYYY-MM-DD") %>
updated: <% tp.date.now("YYYY-MM-DD") %>
author:
status: 状态/进行中
type: moc
tags:
  - 类型/MOC
  - 领域/
confidence: 待验证
---

# <% tp.file.title %>

> 一句话定义这个领域。

---

## 🧠 核心概念
- [[ ]]

## 🛠 方法论
- [[ ]]

## 📦 已沉淀的产品
- [[ ]]

## 📚 核心素材(需 Dataview 插件)

```dataview
LIST
FROM "01-Sources·原始素材"
WHERE contains(file.name, "<关键词>")
SORT file.ctime DESC
LIMIT 10
```

## ⚠️ 常见误区
-

## 🔗 关联 MOC
- [[MOC-XXX]]
