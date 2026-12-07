# مكتبة pdb_attach للغة APL

مكتبة pdb_attach للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pdb_attach`.

## التثبيت

```
عمار مكتبة تحميل pdb_attach
```

أو من داخل مشروعك:

```apl
استورد pdb_attach
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pdb_attach`، فلازم تكون متسطبة:

```
pip install pdb-attach
```

## الكلمات اللي بتضيفها

**34 عنصراً عربياً** (الدوال: 34، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بدب_اتاتش_بدب_سوكيت_بدب_IO_غلاف` | `pdb_attach.pdb_socket.PdbIOWrapper` | دالة |
| `بدب_اتاتش_بدب_سوكيت_بدب_IO_غلاف_أغلق` | `pdb_attach.pdb_socket.PdbIOWrapper.close` | دالة |
| `بدب_اتاتش_بدب_سوكيت_بدب_IO_غلاف_اقرأ` | `pdb_attach.pdb_socket.PdbIOWrapper.read` | دالة |
| `بدب_اتاتش_بدب_سوكيت_بدب_IO_غلاف_اقرأ_برومبت` | `pdb_attach.pdb_socket.PdbIOWrapper.read_prompt` | دالة |
| `بدب_اتاتش_بدب_سوكيت_بدب_IO_غلاف_اكتب` | `pdb_attach.pdb_socket.PdbIOWrapper.write` | دالة |
| `بدب_اتاتش_بدب_سوكيت_بدب_IO_غلاف_ريدلين` | `pdb_attach.pdb_socket.PdbIOWrapper.readline` | دالة |
| `بدب_اتاتش_بدب_سوكيت_بدب_IO_غلاف_ريس_يوفيرور` | `pdb_attach.pdb_socket.PdbIOWrapper.raise_eoferror` | دالة |
| `بدب_اتاتش_بدب_سوكيت_بدب_سيرفير` | `pdb_attach.pdb_socket.PdbServer` | دالة |
| `بدب_اتاتش_بدب_سوكيت_بدب_سيرفير_أغلق` | `pdb_attach.pdb_socket.PdbServer.close` | دالة |
| `بدب_اتاتش_بدب_سوكيت_بدب_سيرفير_دو_ينتيراكت` | `pdb_attach.pdb_socket.PdbServer.do_interact` | دالة |
| `بدب_اتاتش_بدب_سوكيت_بدب_سيرفير_ضبط_تراك` | `pdb_attach.pdb_socket.PdbServer.set_trace` | دالة |
| `بدب_اتاتش_بدب_سوكيت_بدب_كلينت` | `pdb_attach.pdb_socket.PdbClient` | دالة |
| `بدب_اتاتش_بدب_سوكيت_بدب_كلينت_ريس_يوفيرور` | `pdb_attach.pdb_socket.PdbClient.raise_eoferror` | دالة |
| `بدب_اتاتش_بدب_سوكيت_بدب_كلينت_ريكف` | `pdb_attach.pdb_socket.PdbClient.recv` | دالة |
| `بدب_اتاتش_بدب_سوكيت_بدب_كلينت_سيند` | `pdb_attach.pdb_socket.PdbClient.send` | دالة |
| `بدب_اتاتش_بدب_سوكيت_بدب_كلينت_سيند_اند_ريكف` | `pdb_attach.pdb_socket.PdbClient.send_and_recv` | دالة |
| `بدب_اتاتش_بدب_سوكيت_بدب_كلينت_سيند_كمد` | `pdb_attach.pdb_socket.PdbClient.send_cmd` | دالة |
| `بدب_اتاتش_بدب_سوكيت_بدب_كلينت_كونيكت` | `pdb_attach.pdb_socket.PdbClient.connect` | دالة |
| `بدب_اتاتش_بدب_سوكيت_بدب_ينتيراكتيف_كونسول` | `pdb_attach.pdb_socket.PdbInteractiveConsole` | دالة |
| `بدب_اتاتش_بدب_سوكيت_بدب_ينتيراكتيف_كونسول_اكتب` | `pdb_attach.pdb_socket.PdbInteractiveConsole.write` | دالة |
| `بدب_اتاتش_بدب_سوكيت_بدب_ينتيراكتيف_كونسول_راو_ينبوت` | `pdb_attach.pdb_socket.PdbInteractiveConsole.raw_input` | دالة |
| `بدب_اتاتش_بدب_سيجنال_بدب_سيجنال` | `pdb_attach.pdb_signal.PdbSignal` | دالة |
| `بدب_اتاتش_بدب_سيجنال_بدب_سيجنال_دو_ديتاتش` | `pdb_attach.pdb_signal.PdbSignal.do_detach` | دالة |
| `بدب_اتاتش_بدب_سيجنال_بدب_سيجنال_ليستين` | `pdb_attach.pdb_signal.PdbSignal.listen` | دالة |
| `بدب_اتاتش_بدب_سيجنال_بدب_سيجنال_ونليستين` | `pdb_attach.pdb_signal.PdbSignal.unlisten` | دالة |
| `بدب_اتاتش_بدب_سيجنال_بدب_سيجنالير` | `pdb_attach.pdb_signal.PdbSignaler` | دالة |
| `بدب_اتاتش_بدب_سيجنال_بدب_سيجنالير_كونيكت` | `pdb_attach.pdb_signal.PdbSignaler.connect` | دالة |
| `بدب_اتاتش_ديتاتش_بدب_ديتاتش` | `pdb_attach.detach.PdbDetach` | دالة |
| `بدب_اتاتش_ديتاتش_بدب_ديتاتش_اتاتش_بريكمد_هاندلير` | `pdb_attach.detach.PdbDetach.attach_precmd_handler` | دالة |
| `بدب_اتاتش_ديتاتش_بدب_ديتاتش_بريكمد` | `pdb_attach.detach.PdbDetach.precmd` | دالة |
| `بدب_اتاتش_ديتاتش_بدب_ديتاتش_دو_ديتاتش` | `pdb_attach.detach.PdbDetach.do_detach` | دالة |
| `بدب_اتاتش_ديتاتش_بريكمد_لوجير` | `pdb_attach.detach.precmd_logger` | دالة |
| `بدب_اتاتش_ليستين` | `pdb_attach.listen` | دالة |
| `بدب_اتاتش_ونليستين` | `pdb_attach.unlisten` | دالة |
