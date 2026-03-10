const { test, expect } = require('@playwright/test');

test('Baidu search for AI测试', async ({ page }) => {
  await page.goto('https://www.baidu.com', { waitUntil: 'domcontentloaded' });

  await page.getByRole('textbox').fill('AI测试');
  await page.getByRole('button', { name: /百度一下|搜索/ }).click();

  await page.waitForLoadState('domcontentloaded');
  await expect(page).toHaveURL(/wd=AI%E6%B5%8B%E8%AF%95|word=AI%E6%B5%8B%E8%AF%95/);
  await expect(page.locator('body')).toContainText('AI测试');
});
