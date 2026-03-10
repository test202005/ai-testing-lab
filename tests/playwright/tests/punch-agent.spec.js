const { test, expect } = require('@playwright/test');

test('submit text and verify result', async ({ page }) => {
  await page.goto('http://localhost:5173', { waitUntil: 'domcontentloaded' });

  const nameInput = page.getByPlaceholder('请输入你的名字');
  if (await nameInput.isVisible().catch(() => false)) {
    await nameInput.fill('Playwright');
    await page.getByRole('button', { name: /保存|Save|确定|确认/ }).first().click();
    await page.locator('.modal-overlay').first().waitFor({ state: 'hidden', timeout: 5000 }).catch(() => {});
  }

  await page
    .getByPlaceholder(/记录今天的工作/)
    .fill('AI自动化测试');
  await page.getByRole('button', { name: /^提交$/ }).click();

  await expect(page.locator('body')).toContainText('AI自动化测试');
});



