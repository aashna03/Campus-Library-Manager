1. Why is LibraryItem abstract, and what happens if DVD forgets to write late_fee()? 

LibraryItem is only a shared blueprint, a generic item has no late fee rate, so it should never exist on its own. Marking late_fee() with @abstractmethod forces every child class to supply its own rate. If DVD forgets it, Python refuses to create a DVD object and raises a TypeError ("Can't instantiate abstract class DVD abstract method 'late_fee'"), so the mistake is caught immediately instead of producing a wrong fee later.


2. What happens when you read item.__available from outside the class, and why do we use is_available() instead?

It raises an AttributeError, because Python renames a double underscore attribute inside the class to _LibraryItem__available, so the plain name does not exist outside. We use is_available() so the flag can only be changed through mark_borrowed() and mark_returned(). This keeps the state consistent, and the internal storage can change later without breaking code that uses the item.


3. What is the difference between LibraryItem.total_items and self.title?

(total_items) is a class attribute, there is one copy stored on the class and shared by every item, and it counts how many items have been created.
(self.title) is an instance attribute, each object has its own copy, so every item keeps its own title.