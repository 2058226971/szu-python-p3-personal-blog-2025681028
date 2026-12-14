import os
import time
from playwright.sync_api import sync_playwright

BASE = 'http://127.0.0.1:8000'
EV = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'evidence')
os.makedirs(EV, exist_ok=True)


def shot(page, name):
    page.screenshot(path=os.path.join(EV, name), full_page=True)
    print('saved', name)


with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)

    # 1. Guest: public homepage
    guest = browser.new_context(viewport={'width': 1280, 'height': 900}, device_scale_factor=2)
    g = guest.new_page()
    g.goto(BASE, wait_until='networkidle')
    time.sleep(2)
    shot(g, '01_public_homepage.png')

    # Register page
    g.goto(BASE + '/register/', wait_until='networkidle')
    time.sleep(1)
    shot(g, '06_register.png')

    # Guest tries to edit -> redirected to login
    g.goto(BASE + '/post/1/edit/', wait_until='networkidle')
    time.sleep(1)
    shot(g, '02_guest_redirect_login.png')
    print('guest edit url ->', g.url)
    guest.close()

    # 2. Mina logs in, edits her post, saves
    mina = browser.new_context(viewport={'width': 1280, 'height': 900}, device_scale_factor=2)
    m = mina.new_page()
    m.goto(BASE + '/login/', wait_until='networkidle')
    m.fill('#id_username', 'Mina')
    m.fill('#id_password', 'BlogDemo@2026')
    m.click('button[type=submit]')
    m.wait_for_load_state('networkidle')
    print('mina login ->', m.url)

    # go to edit form, change title, screenshot the edit form with loaded values
    m.goto(BASE + '/post/1/edit/', wait_until='networkidle')
    time.sleep(1)
    shot(m, '03_author_edit_form.png')

    # perform the real edit
    m.fill('#id_title', '关于"先做完"这件事，我的一点歪理（已修订）')
    m.click('.post-form button[type=submit]')
    m.wait_for_load_state('networkidle')
    time.sleep(1)
    shot(m, '04_author_saved_edit.png')
    print('saved post detail ->', m.url)
    mina.close()

    # 3. Kai logs in and tries to edit Mina's post -> 403
    kai = browser.new_context(viewport={'width': 1280, 'height': 900}, device_scale_factor=2)
    k = kai.new_page()
    k.goto(BASE + '/login/', wait_until='networkidle')
    k.fill('#id_username', 'Kai')
    k.fill('#id_password', 'BlogDemo@2026')
    k.click('button[type=submit]')
    k.wait_for_load_state('networkidle')
    print('kai login ->', k.url)
    k.goto(BASE + '/post/1/edit/', wait_until='networkidle')
    time.sleep(1)
    print('kai edit status url ->', k.url)
    shot(k, '05_other_account_forbidden.png')
    kai.close()

    browser.close()
    print('ALL DONE')
