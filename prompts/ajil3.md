# Ажил 3: AI-ийн түүхий гаралт

- AI: Gemini
- Загвар: Gemini 4 family
- Огноо: 2026-12-18

## Prompt

Playwright тест `page.locator('#loginBtn').click()` нь шинэчилсэн хуудас дээр
унасан (TimeoutError: locator.click, waiting for locator('#loginBtn')).
Доорх нь шинэчилсэн хуудасны HTML. Эвдэрсэн #loginBtn локаторын оронд шинэ
локатор санал болго. Санал болгосон локатор бүрийн итгэлцлийн үндэслэлийг
(ямар шалтгаанаар найдвартай эсвэл тогтворгүй вэ) тайлбарла. Хамгийн сайн нэг
локаторыг сонго.

```
<!DOCTYPE html>
<html lang="mn">
<head><meta charset="utf-8"><title>Нэвтрэх — v2 (шинэчилсэн дизайн)</title></head>
<body>
  <header><h1>Тавтай морил</h1></header>
  <main>
    <form class="auth-form">
      <div class="field"><input name="user_email" type="email" placeholder="И-мэйл хаяг"></div>
      <div class="field"><input name="user_password" type="password" placeholder="Нууц үг"></div>
      <button class="btn btn-primary" type="submit">Нэвтрэх</button>
    </form>
  </main>
</body>
</html>]
```

## AI-ийн хариулт (түүхий, засаагүй)

```
Локатор,Итгэлцлийн түвшин,Шалтгаан (Найдвартай / Тогтворгүй)
"page.getByRole('button', { name: 'Нэвтрэх' })",Өндөр,"Найдвартай. Playwright-ийн санал болгодог хэрэглэгчдэд чиглэсэн (user-facing) локатор. <button>-ийн implicit button үүрэг болон харагдах нэрийг (Нэвтрэх) шалгадаг тул CSS/layout өөрчлөгдөхөд тэсвэртэй. Хэрэв хуудсанд өөр ""Нэвтрэх"" товч нэмэгдвэл .auth-form-оор давхар хязгаарлах шаардлага гарч болно."
"page.locator('form.auth-form button[type=""submit""]')",Дунд,"Хэсэгчлэн найдвартай. Формын бүтэц болон type=""submit"" нь нэвтрэх товчийг зөв зааж өгнө. Гэхдээ CSS класс (.auth-form) эсвэл DOM-ийн гүнд өөр submit товч (жишээ нь нууц үг сэргээх) нэмэгдвэл эвдрэх эрсдэлтэй."
"page.getByRole('button', { name: /нэвтрэх/i })",Дунд–Өндөр,"Найдвартай (уян хатан). Үсгийн том, жижгийн ялгааг үл тоох (i) тул текстэд бага зэрэг өөрчлөлт ороход ажиллана. Гэхдээ ""Нэвтрэхээс гарах"" гэх мэт дэд үг таарах эрсдэлтэй тул нарийн тексттэй үед тогтмол мөрийн ('Нэвтрэх') хувилбар нь илүү цэвэр."
page.locator('button.btn.btn-primary'),Бага,"Тогтворгүй. Загварчлалын (utility/design system) классуудаас шууд хамаарна. Дизайны шинэчлэлээр өнгө, хэмжээ эсвэл btn-primary класс өөрчлөгдөхөд амархан унана."
page.locator('main form button').last(),Маш бага,Тогтворгүй. Байрлал болон индексээс (last()) хамаарсан эмзэг локатор. Форм дотор шинэ товч нэмэгдвэл буруу элемент дээр дарна.

Хэрэглэх жишээ
TypeScript
await page.getByRole('button', { name: 'Нэвтрэх' }).click();
Хэрэв ирээдүйд ижил нэртэй өөр товч нэмэгдвэл формын хүрээнд давхар хязгаарлаж болно:

TypeScript
await page.locator('form.auth-form').getByRole('button', { name: 'Нэвтрэх' }).click();
(Урт хугацааны регресс тестэд хөгжүүлэлтийн талаас data-testid="login-submit" гэх мэт тусгай тест атрибут нэмүүлэх нь орчуулгын өөрчлөлтөөс ч хамгаалах сайн практик.)
```

