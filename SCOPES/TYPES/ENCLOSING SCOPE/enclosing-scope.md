# Enclosing scope
- Enclosing scope refers to the scope of an outer function that contains another function.
- It is also known as the nonlocal scope.
- It occurs when we define a function inside another function.
- The inner function can access variables declared in its nearest enclosing function.
- Enclosing variables are not global variables.
- We can use the nonlocal keyword to modify an enclosing variable from an inner function.
- The nonlocal keyword works only with variables defined in an enclosing function.