const { test, expect } = require('@playwright/test');

test('이름을 입력하면 인사한다', async ({ page }) => {
  await page.goto('/');
  await page.getByLabel('이름', { exact: true }).fill('민수');
  await page.getByRole('button', { name: '인사하기' }).click();
  await expect(page.getByRole('status')).toHaveText('민수님, 안녕하세요!');
});

test('빈 이름이면 입력 안내를 표시한다', async ({ page }) => {
  await page.goto('/');
  await page.getByRole('button', { name: '인사하기' }).click();
  await expect(page.getByRole('status')).toHaveText('이름을 입력해 주세요.');
});