---
title: "Login"
permalink: /login/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

You sign in to ConnectPath with your Amazon Connect user. Your organization must first complete [Onboarding](/onboarding/).

## Before you start

- Get your **instance alias**, or your organization's ConnectPath address, from your administrator. The address looks like `https://go.connectpath.cx/your-instance-alias`.
- Allow pop-ups for the ConnectPath address in your browser. Amazon Connect opens its sign-in page in a pop-up window.
- Check the [System Requirements](/system-requirements/).

## Sign in

1. Open the ConnectPath address you were given. The page already knows your instance. If you open `https://go.connectpath.cx` instead, enter your alias in **Instance alias**.
2. Select **Secure Login**.
3. Sign in to Amazon Connect in the pop-up window. If your organization uses single sign-on (SAML), sign in with your company account. Otherwise, use your Amazon Connect user name and password.
4. ConnectPath shows your account, instance and Region. Check that they are right, then select **Go To Application**.

To skip step 4 next time, select **Do not show this window again** before you continue. You can change this later with **Skip Go To Application** in [My Preferences](/my-preferences/).

## The first page you see

ConnectPath opens the page set as **Favorite Tab** in [My Preferences](/my-preferences/). If you have not set one, you see **Home**, or **Customer Engagement** if you do not have the **Home tab** permission.

## Allow your microphone

If you use a soft phone, ConnectPath needs your microphone. Without it you cannot take or make calls.

1. When the browser asks to use your microphone, select **Allow**.
2. If you blocked it before, select the icon to the left of the web address, open the site settings and set **Microphone** to **Allow**.
3. Reload the page.

You can test your microphone and speakers in [My Preferences](/my-preferences/#check-your-microphone-and-speakers).

## If you cannot sign in

| What you see | What to do |
|---|---|
| "Sign-in didn't complete. Check your instance alias, make sure pop-ups are allowed, and try again." | Check the spelling of the alias. Then allow pop-ups for the ConnectPath address and select **Secure Login** again. |
| "Waiting for successful Amazon Connect authentication... (See pop-up)" | Find the Amazon Connect window and finish signing in. If no window opened, your browser blocked it. Allow pop-ups and try again. |
| "Your account has been authenticated with Amazon, but has not been onboarded with ConnectPath yet." | Your organization has not finished [Onboarding](/onboarding/). Contact your administrator. |
| You were signed out with the message that you logged in from another device or tab | Use ConnectPath in one tab at a time. |

If you still cannot sign in, see [Troubleshooting](/troubleshooting/) or contact [ConnectPath support](mailto:connectpathsupport@cloudhesive.com).

## Sign out

Select your name at the bottom of the side navigation, then select **Log out**. You can also select **Log Out** from the status menu in the header when you are not on a call.
