# Splitting code edge cases

## Multi-line signature

### Input

```python
def testy_mctest(
        self,
):
    """
    old
    """
    verify()

```

### Before

```python
def testy_mctest(
        self,
):
```

### After

```python
    verify()

```

### Tab

`'    '`

## Async method

### Input

```python
async def testy_mctest():
    """
    old
    """
    verify()

```

### Before

```python
async def testy_mctest():
```

### After

```python
    verify()

```

### Tab

`'    '`

## One-line docstring

### Input

```python
def testy_mctest():
    """old"""
    verify()
    return 1

```

### Before

```python
def testy_mctest():
```

### After

```python
    verify()
    return 1

```

### Tab

`'    '`

## Same method name in two classes

### Input

```python
class A:
    def testy_mctest(self):
        """
        old
        """
        verify(1)

class B:
    def testy_mctest(self):
        """
        other
        """
        verify(2)

```

### Before

```python
class A:
    def testy_mctest(self):
```

### After

```python
        verify(1)

class B:
    def testy_mctest(self):
        """
        other
        """
        verify(2)

```

### Tab

`'        '`

