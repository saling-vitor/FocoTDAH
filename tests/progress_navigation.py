"""Navigate using visible V4.1 categories; retain flat navigation for baseline fixtures."""
import re
def progress_click(page, selector):
    target=page.locator(selector)
    if page.locator('[data-progress-category]').count() and not target.is_visible():
        value=re.search(r'data-value=([^\]\s]+)',selector).group(1).strip("\"'")
        if '#atlasGlobalNav' in selector:
            category={'map':'journey','missions':'journey','history':'journey','campaigns':'strategy','expeditions':'strategy','compass':'strategy','gallery':'collection','specials':'collection','studio':'collection','audit':'collection'}[value]
        else:
            category='journey' if value=='journey' else 'study'
        page.locator('[data-progress-category='+category+']').click()
        if value=='journey' and not target.is_visible() and page.locator('#atlasGlobalNav [data-value=map]').count():
            target=page.locator('#atlasGlobalNav [data-value=map]')
    target.click()
