"""مولّد تلقائياً — مكتبة anticaptchaofficial لـ APL.

مكتبة anticaptchaofficial للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية anticaptchaofficial، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ANTICAPTCHAOFFICIAL_FUNCS = {
    "انتيكابتشاوفيسيال_التشابروكسيليس_التشا_بروكسيليس": "anticaptchaofficial.altchaproxyless.altchaProxyless",
    "انتيكابتشاوفيسيال_التشابروكسيليس_التشا_بروكسيليس_سولف_اند_ريتورن_سولوتيون": "anticaptchaofficial.altchaproxyless.altchaProxyless.solve_and_return_solution",
    "انتيكابتشاوفيسيال_التشابروكسيليس_التشا_بروكسيليس_ضبط_تشالينج_جسون": "anticaptchaofficial.altchaproxyless.altchaProxyless.set_challenge_json",
    "انتيكابتشاوفيسيال_التشابروكسيليس_التشا_بروكسيليس_ضبط_تشالينج_ورل": "anticaptchaofficial.altchaproxyless.altchaProxyless.set_challenge_url",
    "انتيكابتشاوفيسيال_التشابروكسيون_التشا_بروكسيون": "anticaptchaofficial.altchaproxyon.altchaProxyon",
    "انتيكابتشاوفيسيال_التشابروكسيون_التشا_بروكسيون_سولف_اند_ريتورن_سولوتيون": "anticaptchaofficial.altchaproxyon.altchaProxyon.solve_and_return_solution",
    "انتيكابتشاوفيسيال_التشابروكسيون_التشا_بروكسيون_ضبط_تشالينج_جسون": "anticaptchaofficial.altchaproxyon.altchaProxyon.set_challenge_json",
    "انتيكابتشاوفيسيال_التشابروكسيون_التشا_بروكسيون_ضبط_تشالينج_ورل": "anticaptchaofficial.altchaproxyon.altchaProxyon.set_challenge_url",
    "انتيكابتشاوفيسيال_امازونبروكسيليس_امازون_بروكسيليس": "anticaptchaofficial.amazonproxyless.amazonProxyless",
    "انتيكابتشاوفيسيال_امازونبروكسيليس_امازون_بروكسيليس_سولف_اند_ريتورن_سولوتيون": "anticaptchaofficial.amazonproxyless.amazonProxyless.solve_and_return_solution",
    "انتيكابتشاوفيسيال_امازونبروكسيليس_امازون_بروكسيليس_ضبط_تشالينج_سكريبت": "anticaptchaofficial.amazonproxyless.amazonProxyless.set_challenge_script",
    "انتيكابتشاوفيسيال_امازونبروكسيليس_امازون_بروكسيليس_ضبط_جسابي_سكريبت": "anticaptchaofficial.amazonproxyless.amazonProxyless.set_jsapi_script",
    "انتيكابتشاوفيسيال_امازونبروكسيليس_امازون_بروكسيليس_ضبط_كابتشا_سكريبت": "anticaptchaofficial.amazonproxyless.amazonProxyless.set_captcha_script",
    "انتيكابتشاوفيسيال_امازونبروكسيليس_امازون_بروكسيليس_ضبط_كونتيكست": "anticaptchaofficial.amazonproxyless.amazonProxyless.set_context",
    "انتيكابتشاوفيسيال_امازونبروكسيليس_امازون_بروكسيليس_ضبط_واف_نوع": "anticaptchaofficial.amazonproxyless.amazonProxyless.set_waf_type",
    "انتيكابتشاوفيسيال_امازونبروكسيليس_امازون_بروكسيليس_ضبط_يف": "anticaptchaofficial.amazonproxyless.amazonProxyless.set_iv",
    "انتيكابتشاوفيسيال_امازونبروكسيون_امازون_بروكسيون": "anticaptchaofficial.amazonproxyon.amazonProxyon",
    "انتيكابتشاوفيسيال_امازونبروكسيون_امازون_بروكسيون_سولف_اند_ريتورن_سولوتيون": "anticaptchaofficial.amazonproxyon.amazonProxyon.solve_and_return_solution",
    "انتيكابتشاوفيسيال_امازونبروكسيون_امازون_بروكسيون_ضبط_تشالينج_سكريبت": "anticaptchaofficial.amazonproxyon.amazonProxyon.set_challenge_script",
    "انتيكابتشاوفيسيال_امازونبروكسيون_امازون_بروكسيون_ضبط_جسابي_سكريبت": "anticaptchaofficial.amazonproxyon.amazonProxyon.set_jsapi_script",
    "انتيكابتشاوفيسيال_امازونبروكسيون_امازون_بروكسيون_ضبط_كابتشا_سكريبت": "anticaptchaofficial.amazonproxyon.amazonProxyon.set_captcha_script",
    "انتيكابتشاوفيسيال_امازونبروكسيون_امازون_بروكسيون_ضبط_كونتيكست": "anticaptchaofficial.amazonproxyon.amazonProxyon.set_context",
    "انتيكابتشاوفيسيال_امازونبروكسيون_امازون_بروكسيون_ضبط_واف_نوع": "anticaptchaofficial.amazonproxyon.amazonProxyon.set_waf_type",
    "انتيكابتشاوفيسيال_امازونبروكسيون_امازون_بروكسيون_ضبط_يف": "anticaptchaofficial.amazonproxyon.amazonProxyon.set_iv",
    "انتيكابتشاوفيسيال_انتيبوتكوكيتاسك_انتيبوتكوكي_تاسك": "anticaptchaofficial.antibotcookietask.antibotcookieTask",
    "انتيكابتشاوفيسيال_انتيبوتكوكيتاسك_انتيبوتكوكي_تاسك_سولف_اند_ريتورن_سولوتيون": "anticaptchaofficial.antibotcookietask.antibotcookieTask.solve_and_return_solution",
    "انتيكابتشاوفيسيال_انتيجاتيتاسك_انتيجات_تاسك": "anticaptchaofficial.antigatetask.antigateTask",
    "انتيكابتشاوفيسيال_انتيجاتيتاسك_انتيجات_تاسك_بوش_فاريابل": "anticaptchaofficial.antigatetask.antigateTask.push_variable",
    "انتيكابتشاوفيسيال_انتيجاتيتاسك_انتيجات_تاسك_سولف_اند_ريتورن_سولوتيون": "anticaptchaofficial.antigatetask.antigateTask.solve_and_return_solution",
    "انتيكابتشاوفيسيال_انتيجاتيتاسك_انتيجات_تاسك_سيند_انتيجات_تاسك": "anticaptchaofficial.antigatetask.antigateTask.send_antigate_task",
    "انتيكابتشاوفيسيال_انتيجاتيتاسك_انتيجات_تاسك_ضبط_تيمبلات_اسم": "anticaptchaofficial.antigatetask.antigateTask.set_template_name",
    "انتيكابتشاوفيسيال_انتيجاتيتاسك_انتيجات_تاسك_ضبط_دومينس_من_ينتيريست": "anticaptchaofficial.antigatetask.antigateTask.set_domains_of_interest",
    "انتيكابتشاوفيسيال_انتيجاتيتاسك_انتيجات_تاسك_ضبط_فاريابليس": "anticaptchaofficial.antigatetask.antigateTask.set_variables",
    "انتيكابتشاوفيسيال_انتينيتوركينج_انتي_نيتوركينج": "anticaptchaofficial.antinetworking.antiNetworking",
    "انتيكابتشاوفيسيال_انتينيتوركينج_انتي_نيتوركينج_إنشاء_تاسك": "anticaptchaofficial.antinetworking.antiNetworking.create_task",
    "انتيكابتشاوفيسيال_انتينيتوركينج_انتي_نيتوركينج_انتظار_فور_نتيجة": "anticaptchaofficial.antinetworking.antiNetworking.wait_for_result",
    "انتيكابتشاوفيسيال_انتينيتوركينج_انتي_نيتوركينج_جلب_بالانك": "anticaptchaofficial.antinetworking.antiNetworking.get_balance",
    "انتيكابتشاوفيسيال_انتينيتوركينج_انتي_نيتوركينج_جلب_كريديتس_بالانك": "anticaptchaofficial.antinetworking.antiNetworking.get_credits_balance",
    "انتيكابتشاوفيسيال_انتينيتوركينج_انتي_نيتوركينج_جلب_وسير_اجينت": "anticaptchaofficial.antinetworking.antiNetworking.get_user_agent",
    "انتيكابتشاوفيسيال_انتينيتوركينج_انتي_نيتوركينج_جلب_وقت_ستامب": "anticaptchaofficial.antinetworking.antiNetworking.get_time_stamp",
    "انتيكابتشاوفيسيال_انتينيتوركينج_انتي_نيتوركينج_ريبورت_كوريكت_ريكابتشا": "anticaptchaofficial.antinetworking.antiNetworking.report_correct_recaptcha",
    "انتيكابتشاوفيسيال_انتينيتوركينج_انتي_نيتوركينج_ريبورت_ينكوريكت_ريكابتشا": "anticaptchaofficial.antinetworking.antiNetworking.report_incorrect_recaptcha",
    "انتيكابتشاوفيسيال_انتينيتوركينج_انتي_نيتوركينج_ريبورت_ينكوريكت_هكابتشا": "anticaptchaofficial.antinetworking.antiNetworking.report_incorrect_hcaptcha",
    "انتيكابتشاوفيسيال_انتينيتوركينج_انتي_نيتوركينج_ريبورت_ينكوريكت_يماج_كابتشا": "anticaptchaofficial.antinetworking.antiNetworking.report_incorrect_image_captcha",
    "انتيكابتشاوفيسيال_انتينيتوركينج_انتي_نيتوركينج_سجل": "anticaptchaofficial.antinetworking.antiNetworking.log",
    "انتيكابتشاوفيسيال_انتينيتوركينج_انتي_نيتوركينج_ضبط_أدنى_طول": "anticaptchaofficial.antinetworking.antiNetworking.set_minLength",
    "انتيكابتشاوفيسيال_انتينيتوركينج_انتي_نيتوركينج_ضبط_أقصى_طول": "anticaptchaofficial.antinetworking.antiNetworking.set_maxLength",
    "انتيكابتشاوفيسيال_انتينيتوركينج_انتي_نيتوركينج_ضبط_بروكسي_ادريس": "anticaptchaofficial.antinetworking.antiNetworking.set_proxy_address",
    "انتيكابتشاوفيسيال_انتينيتوركينج_انتي_نيتوركينج_ضبط_بروكسي_باسورد": "anticaptchaofficial.antinetworking.antiNetworking.set_proxy_password",
    "انتيكابتشاوفيسيال_انتينيتوركينج_انتي_نيتوركينج_ضبط_بروكسي_بورت": "anticaptchaofficial.antinetworking.antiNetworking.set_proxy_port",
    "انتيكابتشاوفيسيال_انتينيتوركينج_انتي_نيتوركينج_ضبط_بروكسي_لوجين": "anticaptchaofficial.antinetworking.antiNetworking.set_proxy_login",
    "انتيكابتشاوفيسيال_انتينيتوركينج_انتي_نيتوركينج_ضبط_بروكسي_نوع": "anticaptchaofficial.antinetworking.antiNetworking.set_proxy_type",
    "انتيكابتشاوفيسيال_انتينيتوركينج_انتي_نيتوركينج_ضبط_بول_حجم": "anticaptchaofficial.antinetworking.antiNetworking.set_poolSize",
    "انتيكابتشاوفيسيال_انتينيتوركينج_انتي_نيتوركينج_ضبط_بيانات_س": "anticaptchaofficial.antinetworking.antiNetworking.set_data_s",
    "انتيكابتشاوفيسيال_انتينيتوركينج_انتي_نيتوركينج_ضبط_سوفت_يد": "anticaptchaofficial.antinetworking.antiNetworking.set_soft_id",
    "انتيكابتشاوفيسيال_انتينيتوركينج_انتي_نيتوركينج_ضبط_فراس": "anticaptchaofficial.antinetworking.antiNetworking.set_phrase",
    "انتيكابتشاوفيسيال_انتينيتوركينج_انتي_نيتوركينج_ضبط_فيربوس": "anticaptchaofficial.antinetworking.antiNetworking.set_verbose",
    "انتيكابتشاوفيسيال_انتينيتوركينج_انتي_نيتوركينج_ضبط_كاس": "anticaptchaofficial.antinetworking.antiNetworking.set_case",
    "انتيكابتشاوفيسيال_انتينيتوركينج_انتي_نيتوركينج_ضبط_كوكيس": "anticaptchaofficial.antinetworking.antiNetworking.set_cookies",
    "انتيكابتشاوفيسيال_انتينيتوركينج_انتي_نيتوركينج_ضبط_كومينت": "anticaptchaofficial.antinetworking.antiNetworking.set_comment",
    "انتيكابتشاوفيسيال_انتينيتوركينج_انتي_نيتوركينج_ضبط_ماث": "anticaptchaofficial.antinetworking.antiNetworking.set_math",
    "انتيكابتشاوفيسيال_انتينيتوركينج_انتي_نيتوركينج_ضبط_مفتاح": "anticaptchaofficial.antinetworking.antiNetworking.set_key",
    "انتيكابتشاوفيسيال_انتينيتوركينج_انتي_نيتوركينج_ضبط_نوميريك": "anticaptchaofficial.antinetworking.antiNetworking.set_numeric",
    "انتيكابتشاوفيسيال_انتينيتوركينج_انتي_نيتوركينج_ضبط_هل_ينتيربريس": "anticaptchaofficial.antinetworking.antiNetworking.set_is_enterprise",
    "انتيكابتشاوفيسيال_انتينيتوركينج_انتي_نيتوركينج_ضبط_هل_ينفيسيبل": "anticaptchaofficial.antinetworking.antiNetworking.set_is_invisible",
    "انتيكابتشاوفيسيال_انتينيتوركينج_انتي_نيتوركينج_ضبط_وسير_اجينت": "anticaptchaofficial.antinetworking.antiNetworking.set_user_agent",
    "انتيكابتشاوفيسيال_انتينيتوركينج_انتي_نيتوركينج_ضبط_ويبسيت_ستوكين": "anticaptchaofficial.antinetworking.antiNetworking.set_website_stoken",
    "انتيكابتشاوفيسيال_انتينيتوركينج_انتي_نيتوركينج_ضبط_ويبسيت_مفتاح": "anticaptchaofficial.antinetworking.antiNetworking.set_website_key",
    "انتيكابتشاوفيسيال_انتينيتوركينج_انتي_نيتوركينج_ضبط_ويبسيت_ورل": "anticaptchaofficial.antinetworking.antiNetworking.set_website_url",
    "انتيكابتشاوفيسيال_انتينيتوركينج_انتي_نيتوركينج_ضبط_ينتيربريس_بيلود": "anticaptchaofficial.antinetworking.antiNetworking.set_enterprise_payload",
    "انتيكابتشاوفيسيال_انتينيتوركينج_انتي_نيتوركينج_ماك_ريكويست": "anticaptchaofficial.antinetworking.antiNetworking.make_request",
    "انتيكابتشاوفيسيال_بروسوبوبروكسيليس_بروسوبو_بروكسيليس": "anticaptchaofficial.prosopoproxyless.prosopoProxyless",
    "انتيكابتشاوفيسيال_بروسوبوبروكسيليس_بروسوبو_بروكسيليس_سولف_اند_ريتورن_سولوتيون": "anticaptchaofficial.prosopoproxyless.prosopoProxyless.solve_and_return_solution",
    "انتيكابتشاوفيسيال_بروسوبوبروكسيون_بروسوبو_بروكسيون": "anticaptchaofficial.prosopoproxyon.prosopoProxyon",
    "انتيكابتشاوفيسيال_بروسوبوبروكسيون_بروسوبو_بروكسيون_سولف_اند_ريتورن_سولوتيون": "anticaptchaofficial.prosopoproxyon.prosopoProxyon.solve_and_return_solution",
    "انتيكابتشاوفيسيال_تورنستيليبروكسيليس_تورنستيل_بروكسيليس": "anticaptchaofficial.turnstileproxyless.turnstileProxyless",
    "انتيكابتشاوفيسيال_تورنستيليبروكسيليس_تورنستيل_بروكسيليس_سولف_اند_ريتورن_سولوتيون": "anticaptchaofficial.turnstileproxyless.turnstileProxyless.solve_and_return_solution",
    "انتيكابتشاوفيسيال_تورنستيليبروكسيليس_تورنستيل_بروكسيليس_ضبط_اكتيون": "anticaptchaofficial.turnstileproxyless.turnstileProxyless.set_action",
    "انتيكابتشاوفيسيال_تورنستيليبروكسيليس_تورنستيل_بروكسيليس_ضبط_تشلباجيداتا": "anticaptchaofficial.turnstileproxyless.turnstileProxyless.set_chlpagedata",
    "انتيكابتشاوفيسيال_تورنستيليبروكسيليس_تورنستيل_بروكسيليس_ضبط_كداتا": "anticaptchaofficial.turnstileproxyless.turnstileProxyless.set_cdata",
    "انتيكابتشاوفيسيال_تورنستيليبروكسيون_تورنستيل_بروكسيون": "anticaptchaofficial.turnstileproxyon.turnstileProxyon",
    "انتيكابتشاوفيسيال_تورنستيليبروكسيون_تورنستيل_بروكسيون_سولف_اند_ريتورن_سولوتيون": "anticaptchaofficial.turnstileproxyon.turnstileProxyon.solve_and_return_solution",
    "انتيكابتشاوفيسيال_تورنستيليبروكسيون_تورنستيل_بروكسيون_ضبط_اكتيون": "anticaptchaofficial.turnstileproxyon.turnstileProxyon.set_action",
    "انتيكابتشاوفيسيال_تورنستيليبروكسيون_تورنستيل_بروكسيون_ضبط_تشلباجيداتا": "anticaptchaofficial.turnstileproxyon.turnstileProxyon.set_chlpagedata",
    "انتيكابتشاوفيسيال_تورنستيليبروكسيون_تورنستيل_بروكسيون_ضبط_كداتا": "anticaptchaofficial.turnstileproxyon.turnstileProxyon.set_cdata",
    "انتيكابتشاوفيسيال_جيتيستبروكسيليس_جيتيست_بروكسيليس": "anticaptchaofficial.geetestproxyless.geetestProxyless",
    "انتيكابتشاوفيسيال_جيتيستبروكسيليس_جيتيست_بروكسيليس_سولف_اند_ريتورن_سولوتيون": "anticaptchaofficial.geetestproxyless.geetestProxyless.solve_and_return_solution",
    "انتيكابتشاوفيسيال_جيتيستبروكسيليس_جيتيست_بروكسيليس_ضبط_تشالينج_مفتاح": "anticaptchaofficial.geetestproxyless.geetestProxyless.set_challenge_key",
    "انتيكابتشاوفيسيال_جيتيستبروكسيليس_جيتيست_بروكسيليس_ضبط_جت_مفتاح": "anticaptchaofficial.geetestproxyless.geetestProxyless.set_gt_key",
    "انتيكابتشاوفيسيال_جيتيستبروكسيليس_جيتيست_بروكسيليس_ضبط_جس_ابي_دومين": "anticaptchaofficial.geetestproxyless.geetestProxyless.set_js_api_domain",
    "انتيكابتشاوفيسيال_جيتيستبروكسيليس_جيتيست_بروكسيليس_ضبط_جيتيست_ليب": "anticaptchaofficial.geetestproxyless.geetestProxyless.set_geetest_lib",
    "انتيكابتشاوفيسيال_جيتيستبروكسيليس_جيتيست_بروكسيليس_ضبط_فيرسيون": "anticaptchaofficial.geetestproxyless.geetestProxyless.set_version",
    "انتيكابتشاوفيسيال_جيتيستبروكسيليس_جيتيست_بروكسيليس_ضبط_ينيت_باراميتيرس": "anticaptchaofficial.geetestproxyless.geetestProxyless.set_init_parameters",
    "انتيكابتشاوفيسيال_جيتيستبروكسيون_جيتيست_بروكسيون": "anticaptchaofficial.geetestproxyon.geetestProxyon",
    "انتيكابتشاوفيسيال_جيتيستبروكسيون_جيتيست_بروكسيون_سولف_اند_ريتورن_سولوتيون": "anticaptchaofficial.geetestproxyon.geetestProxyon.solve_and_return_solution",
    "انتيكابتشاوفيسيال_جيتيستبروكسيون_جيتيست_بروكسيون_ضبط_تشالينج_مفتاح": "anticaptchaofficial.geetestproxyon.geetestProxyon.set_challenge_key",
    "انتيكابتشاوفيسيال_جيتيستبروكسيون_جيتيست_بروكسيون_ضبط_جت_مفتاح": "anticaptchaofficial.geetestproxyon.geetestProxyon.set_gt_key",
    "انتيكابتشاوفيسيال_جيتيستبروكسيون_جيتيست_بروكسيون_ضبط_جس_ابي_دومين": "anticaptchaofficial.geetestproxyon.geetestProxyon.set_js_api_domain",
    "انتيكابتشاوفيسيال_جيتيستبروكسيون_جيتيست_بروكسيون_ضبط_جيتيست_ليب": "anticaptchaofficial.geetestproxyon.geetestProxyon.set_geetest_lib",
    "انتيكابتشاوفيسيال_جيتيستبروكسيون_جيتيست_بروكسيون_ضبط_فيرسيون": "anticaptchaofficial.geetestproxyon.geetestProxyon.set_version",
    "انتيكابتشاوفيسيال_جيتيستبروكسيون_جيتيست_بروكسيون_ضبط_ينيت_باراميتيرس": "anticaptchaofficial.geetestproxyon.geetestProxyon.set_init_parameters",
    "انتيكابتشاوفيسيال_ريكابتشاف_2_بروكسيليس_ريكابتشا_V_2_بروكسيليس": "anticaptchaofficial.recaptchav2proxyless.recaptchaV2Proxyless",
    "انتيكابتشاوفيسيال_ريكابتشاف_2_بروكسيليس_ريكابتشا_V_2_بروكسيليس_سولف_اند_ريتورن_سولوتيون": "anticaptchaofficial.recaptchav2proxyless.recaptchaV2Proxyless.solve_and_return_solution",
    "انتيكابتشاوفيسيال_ريكابتشاف_2_بروكسيون_ريكابتشا_V_2_بروكسيون": "anticaptchaofficial.recaptchav2proxyon.recaptchaV2Proxyon",
    "انتيكابتشاوفيسيال_ريكابتشاف_2_بروكسيون_ريكابتشا_V_2_بروكسيون_سولف_اند_ريتورن_سولوتيون": "anticaptchaofficial.recaptchav2proxyon.recaptchaV2Proxyon.solve_and_return_solution",
    "انتيكابتشاوفيسيال_ريكابتشاف_2_ينتيربريسيبروكسيليس_ريكابتشا_V_2_ينتيربريس_بروكسيليس": "anticaptchaofficial.recaptchav2enterpriseproxyless.recaptchaV2EnterpriseProxyless",
    "انتيكابتشاوفيسيال_ريكابتشاف_2_ينتيربريسيبروكسيليس_ريكابتشا_V_2_ينتيربريس_بروكسيليس_سولف_اند_ريتورن_سولوتيون": "anticaptchaofficial.recaptchav2enterpriseproxyless.recaptchaV2EnterpriseProxyless.solve_and_return_solution",
    "انتيكابتشاوفيسيال_ريكابتشاف_2_ينتيربريسيبروكسيون_ريكابتشا_V_2_ينتيربريس_بروكسيون": "anticaptchaofficial.recaptchav2enterpriseproxyon.recaptchaV2EnterpriseProxyon",
    "انتيكابتشاوفيسيال_ريكابتشاف_2_ينتيربريسيبروكسيون_ريكابتشا_V_2_ينتيربريس_بروكسيون_سولف_اند_ريتورن_سولوتيون": "anticaptchaofficial.recaptchav2enterpriseproxyon.recaptchaV2EnterpriseProxyon.solve_and_return_solution",
    "انتيكابتشاوفيسيال_ريكابتشاف_3_بروكسيليس_ريكابتشا_V_3_بروكسيليس": "anticaptchaofficial.recaptchav3proxyless.recaptchaV3Proxyless",
    "انتيكابتشاوفيسيال_ريكابتشاف_3_بروكسيليس_ريكابتشا_V_3_بروكسيليس_سولف_اند_ريتورن_سولوتيون": "anticaptchaofficial.recaptchav3proxyless.recaptchaV3Proxyless.solve_and_return_solution",
    "انتيكابتشاوفيسيال_ريكابتشاف_3_بروكسيليس_ريكابتشا_V_3_بروكسيليس_ضبط_أدنى_سكور": "anticaptchaofficial.recaptchav3proxyless.recaptchaV3Proxyless.set_min_score",
    "انتيكابتشاوفيسيال_ريكابتشاف_3_بروكسيليس_ريكابتشا_V_3_بروكسيليس_ضبط_باج_اكتيون": "anticaptchaofficial.recaptchav3proxyless.recaptchaV3Proxyless.set_page_action",
    "انتيكابتشاوفيسيال_ريكابتشاف_3_ينتيربريسيبروكسيليس_ريكابتشا_V_3_ينتيربريس_بروكسيليس": "anticaptchaofficial.recaptchav3enterpriseproxyless.recaptchaV3EnterpriseProxyless",
    "انتيكابتشاوفيسيال_ريكابتشاف_3_ينتيربريسيبروكسيليس_ريكابتشا_V_3_ينتيربريس_بروكسيليس_سولف_اند_ريتورن_سولوتيون": "anticaptchaofficial.recaptchav3enterpriseproxyless.recaptchaV3EnterpriseProxyless.solve_and_return_solution",
    "انتيكابتشاوفيسيال_ريكابتشاف_3_ينتيربريسيبروكسيليس_ريكابتشا_V_3_ينتيربريس_بروكسيليس_ضبط_أدنى_سكور": "anticaptchaofficial.recaptchav3enterpriseproxyless.recaptchaV3EnterpriseProxyless.set_min_score",
    "انتيكابتشاوفيسيال_ريكابتشاف_3_ينتيربريسيبروكسيليس_ريكابتشا_V_3_ينتيربريس_بروكسيليس_ضبط_باج_اكتيون": "anticaptchaofficial.recaptchav3enterpriseproxyless.recaptchaV3EnterpriseProxyless.set_page_action",
    "انتيكابتشاوفيسيال_فريندليكابتشابروكسيليس_فريندلي_كابتشا_بروكسيليس": "anticaptchaofficial.friendlycaptchaproxyless.friendlyCaptchaProxyless",
    "انتيكابتشاوفيسيال_فريندليكابتشابروكسيليس_فريندلي_كابتشا_بروكسيليس_سولف_اند_ريتورن_سولوتيون": "anticaptchaofficial.friendlycaptchaproxyless.friendlyCaptchaProxyless.solve_and_return_solution",
    "انتيكابتشاوفيسيال_فريندليكابتشابروكسيون_فريندلي_كابتشا_بروكسيون": "anticaptchaofficial.friendlycaptchaproxyon.friendlyCaptchaProxyon",
    "انتيكابتشاوفيسيال_فريندليكابتشابروكسيون_فريندلي_كابتشا_بروكسيون_سولف_اند_ريتورن_سولوتيون": "anticaptchaofficial.friendlycaptchaproxyon.friendlyCaptchaProxyon.solve_and_return_solution",
    "انتيكابتشاوفيسيال_فونكابتشابروكسيليس_فونكابتشا_بروكسيليس": "anticaptchaofficial.funcaptchaproxyless.funcaptchaProxyless",
    "انتيكابتشاوفيسيال_فونكابتشابروكسيليس_فونكابتشا_بروكسيليس_سولف_اند_ريتورن_سولوتيون": "anticaptchaofficial.funcaptchaproxyless.funcaptchaProxyless.solve_and_return_solution",
    "انتيكابتشاوفيسيال_فونكابتشابروكسيليس_فونكابتشا_بروكسيليس_ضبط_بيانات_بلوب": "anticaptchaofficial.funcaptchaproxyless.funcaptchaProxyless.set_data_blob",
    "انتيكابتشاوفيسيال_فونكابتشابروكسيليس_فونكابتشا_بروكسيليس_ضبط_جس_ابي_دومين": "anticaptchaofficial.funcaptchaproxyless.funcaptchaProxyless.set_js_api_domain",
    "انتيكابتشاوفيسيال_فونكابتشابروكسيون_فونكابتشا_بروكسيون": "anticaptchaofficial.funcaptchaproxyon.funcaptchaProxyon",
    "انتيكابتشاوفيسيال_فونكابتشابروكسيون_فونكابتشا_بروكسيون_سولف_اند_ريتورن_سولوتيون": "anticaptchaofficial.funcaptchaproxyon.funcaptchaProxyon.solve_and_return_solution",
    "انتيكابتشاوفيسيال_فونكابتشابروكسيون_فونكابتشا_بروكسيون_ضبط_بيانات_بلوب": "anticaptchaofficial.funcaptchaproxyon.funcaptchaProxyon.set_data_blob",
    "انتيكابتشاوفيسيال_فونكابتشابروكسيون_فونكابتشا_بروكسيون_ضبط_جس_ابي_دومين": "anticaptchaofficial.funcaptchaproxyon.funcaptchaProxyon.set_js_api_domain",
    "انتيكابتشاوفيسيال_هكابتشابروكسيليس_ه_كابتشا_بروكسيليس": "anticaptchaofficial.hcaptchaproxyless.hCaptchaProxyless",
    "انتيكابتشاوفيسيال_هكابتشابروكسيليس_ه_كابتشا_بروكسيليس_جلب_ريسبكي": "anticaptchaofficial.hcaptchaproxyless.hCaptchaProxyless.get_respkey",
    "انتيكابتشاوفيسيال_هكابتشابروكسيليس_ه_كابتشا_بروكسيليس_سولف_اند_ريتورن_سولوتيون": "anticaptchaofficial.hcaptchaproxyless.hCaptchaProxyless.solve_and_return_solution",
    "انتيكابتشاوفيسيال_هكابتشابروكسيون_ه_كابتشا_بروكسيون": "anticaptchaofficial.hcaptchaproxyon.hCaptchaProxyon",
    "انتيكابتشاوفيسيال_هكابتشابروكسيون_ه_كابتشا_بروكسيون_جلب_ريسبكي": "anticaptchaofficial.hcaptchaproxyon.hCaptchaProxyon.get_respkey",
    "انتيكابتشاوفيسيال_هكابتشابروكسيون_ه_كابتشا_بروكسيون_سولف_اند_ريتورن_سولوتيون": "anticaptchaofficial.hcaptchaproxyon.hCaptchaProxyon.solve_and_return_solution",
    "انتيكابتشاوفيسيال_يماجيتوكورديناتيس_يماجيتوكورديناتيس": "anticaptchaofficial.imagetocoordinates.imagetocoordinates",
    "انتيكابتشاوفيسيال_يماجيتوكورديناتيس_يماجيتوكورديناتيس_سولف_اند_ريتورن_سولوتيون": "anticaptchaofficial.imagetocoordinates.imagetocoordinates.solve_and_return_solution",
    "انتيكابتشاوفيسيال_يماجيتوكورديناتيس_يماجيتوكورديناتيس_ضبط_نمط": "anticaptchaofficial.imagetocoordinates.imagetocoordinates.set_mode",
    "انتيكابتشاوفيسيال_يماجيكابتشا_يماجيكابتشا": "anticaptchaofficial.imagecaptcha.imagecaptcha",
    "انتيكابتشاوفيسيال_يماجيكابتشا_يماجيكابتشا_سولف_اند_ريتورن_سولوتيون": "anticaptchaofficial.imagecaptcha.imagecaptcha.solve_and_return_solution",
    "انتيكابتشاوفيسيال_يماجيكابتشا_يماجيكابتشا_ضبط_لانجواج_بول": "anticaptchaofficial.imagecaptcha.imagecaptcha.set_language_pool",
    "انتيكابتشاوفيسيال_يماجيكورديناتيس_يماجيكورديناتيس": "anticaptchaofficial.imagecoordinates.imagecoordinates",
    "انتيكابتشاوفيسيال_يماجيكورديناتيس_يماجيكورديناتيس_سولف_اند_ريتورن_سولوتيون": "anticaptchaofficial.imagecoordinates.imagecoordinates.solve_and_return_solution",
    "انتيكابتشاوفيسيال_يماجيكورديناتيس_يماجيكورديناتيس_ضبط_نمط": "anticaptchaofficial.imagecoordinates.imagecoordinates.set_mode",
}

ANTICAPTCHAOFFICIAL_CONSTS = {
}

IMPORT_MODULES = ['anticaptchaofficial', 'anticaptchaofficial.altchaproxyless', 'anticaptchaofficial.altchaproxyon', 'anticaptchaofficial.amazonproxyless', 'anticaptchaofficial.amazonproxyon', 'anticaptchaofficial.antibotcookietask', 'anticaptchaofficial.antigatetask', 'anticaptchaofficial.antinetworking', 'anticaptchaofficial.friendlycaptchaproxyless', 'anticaptchaofficial.friendlycaptchaproxyon', 'anticaptchaofficial.funcaptchaproxyless', 'anticaptchaofficial.funcaptchaproxyon', 'anticaptchaofficial.geetestproxyless', 'anticaptchaofficial.geetestproxyon', 'anticaptchaofficial.hcaptchaproxyless', 'anticaptchaofficial.hcaptchaproxyon', 'anticaptchaofficial.imagecaptcha', 'anticaptchaofficial.imagecoordinates', 'anticaptchaofficial.imagetocoordinates', 'anticaptchaofficial.prosopoproxyless', 'anticaptchaofficial.prosopoproxyon', 'anticaptchaofficial.recaptchav2enterpriseproxyless', 'anticaptchaofficial.recaptchav2enterpriseproxyon', 'anticaptchaofficial.recaptchav2proxyless', 'anticaptchaofficial.recaptchav2proxyon', 'anticaptchaofficial.recaptchav3enterpriseproxyless', 'anticaptchaofficial.recaptchav3proxyless', 'anticaptchaofficial.turnstileproxyless', 'anticaptchaofficial.turnstileproxyon']
IMPORT_CHECK = r"(?<![\w.])(?:anticaptchaofficial)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ANTICAPTCHAOFFICIAL_HELP = [
    "# anticaptchaofficial - مكتبة anticaptchaofficial للغة APL",
]

_ANTICAPTCHAOFFICIAL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _anticaptchaofficial_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ANTICAPTCHAOFFICIAL_CONSTS:
        return ANTICAPTCHAOFFICIAL_CONSTS[word]
    if word in ANTICAPTCHAOFFICIAL_FUNCS:
        return ANTICAPTCHAOFFICIAL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ANTICAPTCHAOFFICIAL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ANTICAPTCHAOFFICIAL_TOKEN.sub(_anticaptchaofficial_replace, text)
