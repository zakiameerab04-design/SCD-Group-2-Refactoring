# Baseline Analysis – Parrot Refactoring Kata

## 1. Project Overview

The Parrot Refactoring Kata is a Python project designed to practice object-oriented refactoring. The main objective is to replace type codes with polymorphism while preserving the original program behavior.

## 2. Identified Code Smells and Refactoring Techniques

### 1. Long Conditional Logic
**Problem:** Different parrot types are handled through conditional statements.

**Technique:** Replace Conditional with Polymorphism.

### 2. Type Code
**Problem:** Parrot behavior depends on a type value instead of separate classes.

**Technique:** Replace Type Code with Subclasses.

### 3. Duplicate Code
**Problem:** Similar calculations and behavior may be repeated for different parrot types.

**Technique:** Extract Method.

### 4. Low Cohesion
**Problem:** A single class or method may handle several different parrot behaviors.

**Technique:** Extract Class and Move Method.

### 5. Poor Naming
**Problem:** Generic variable and method names can make the code difficult to understand.

**Technique:** Rename Method and Rename Variable.

## 3. Refactoring Objectives

- Improve code readability.
- Reduce conditional complexity.
- Apply object-oriented programming principles.
- Use polymorphism for different parrot behaviors.
- Preserve the original external behavior.

## 4. Characterization Testing

Characterization tests will be used to record the existing behavior before refactoring.

The same tests will be executed after every refactoring to ensure that the program continues to produce the expected results.

## 5. Planned Refactoring Steps

1. Analyze the existing Python code.
2. Identify conditional logic and code duplication.
3. Create separate classes for different parrot types where appropriate.
4. Move type-specific behavior into the relevant classes.
5. Rename unclear methods and variables.
6. Run tests after each change.

## 6. Expected Result

The final design will have a cleaner object-oriented structure, reduced conditional logic, improved maintainability, and the same external behavior as the original program.

## 7. Conclusion

This refactoring project will demonstrate how Fowler's refactoring techniques and polymorphism can improve legacy Python code without changing its expected behavior.
