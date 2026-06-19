# tools/site_summary.py

def load_sites():
    """Return a list of site dictionaries with structured metadata."""
    return [
        {
            "title": "金年会·首页",
            "url": "https://index-cn-jnh.com",
            "keywords": ["金年会", "首页", "企业站点"],
            "tags": ["官网", "入口"],
            "summary": "金年会官方门户，提供最新资讯与业务入口。"
        },
        {
            "title": "金年会·产品介绍",
            "url": "https://index-cn-jnh.com/products",
            "keywords": ["金年会", "产品", "解决方案"],
            "tags": ["产品", "服务"],
            "summary": "展示金年会核心产品线与行业解决方案。"
        },
        {
            "title": "金年会·新闻中心",
            "url": "https://index-cn-jnh.com/news",
            "keywords": ["金年会", "新闻", "动态"],
            "tags": ["新闻", "公告"],
            "summary": "金年会公司新闻、行业动态与媒体发布。"
        },
        {
            "title": "金年会·关于我们",
            "url": "https://index-cn-jnh.com/about",
            "keywords": ["金年会", "公司", "简介"],
            "tags": ["关于", "团队"],
            "summary": "了解金年会企业使命、愿景与发展历程。"
        }
    ]

def format_summary(site):
    """Return a formatted summary string for one site."""
    kw = ", ".join(site["keywords"])
    tg = ", ".join(site["tags"])
    return (
        f"站点名称：{site['title']}\n"
        f"URL：{site['url']}\n"
        f"关键词：{kw}\n"
        f"标签：{tg}\n"
        f"说明：{site['summary']}\n"
    )

def generate_all_summaries(sites):
    """Generate structured summaries for all provided sites."""
    output = []
    for idx, site in enumerate(sites, 1):
        output.append(f"===== 站点 {idx} =====")
        output.append(format_summary(site))
    return "\n".join(output)

def main():
    sites = load_sites()
    result = generate_all_summaries(sites)
    print(result)

if __name__ == "__main__":
    main()