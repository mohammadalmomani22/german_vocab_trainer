from django import template

register = template.Library()

@register.filter
def safe_join(value, delimiter):
    """
    Safely join a list of values with a delimiter.
    Handles JSONField lists and other iterables safely.
    """
    if not value:
        return ""
    
    try:
        # Convert to list if it's not already
        if hasattr(value, '__iter__') and not isinstance(value, str):
            return delimiter.join(str(item) for item in value)
        else:
            return str(value)
    except (TypeError, AttributeError):
        return str(value) if value else ""
