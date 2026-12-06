print([__import__('json').loads(__import__('base64').urlsafe_b64decode(p+'==')) for p in input().split('.')[:2]])
