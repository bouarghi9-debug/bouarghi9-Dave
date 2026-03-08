#!/usr/bin/env python3
"""
test_apocalypse.py
Comprehensive test suite for apocalypse_fixed.py
Tests all fixes and ensures no regressions.
"""

import sys
import os
import json
import tempfile
import asyncio
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'projects/debugging-challenge/src'))

from apocalypse_fixed import *


def test_divide() -> None:
    """Test safe division."""
    assert divide(10, 2) == 5.0
    assert divide(10, 0) == float('inf')
    assert divide(-10, 0) == float('-inf')
    assert divide(0, 0) == float('nan')
    print("✅ Division tests passed")


def test_slow_square() -> None:
    """Test square calculation."""
    assert slow_square(2) == 4
    assert slow_square(5) == 25
    assert slow_square(0) == 0
    print("✅ Square tests passed")


def test_average() -> None:
    """Test average calculation."""
    assert average([1, 2, 3, 4, 5]) == 3.0
    assert average([10]) == 10.0
    assert average([]) == 0.0
    assert average() == 0.0
    print("✅ Average tests passed")


def test_factorial() -> None:
    """Test factorial calculation."""
    assert factorial(1) == 1
    assert factorial(5) == 120
    assert factorial(0) == 1
    print("✅ Factorial tests passed")


def test_flatten() -> None:
    """Test list flattening."""
    assert flatten([1, 2, [3, 4]]) == [1, 2, 3, 4]
    assert flatten([1, [2, [3, [4]]]]) == [1, 2, 3, 4]
    assert flatten([]) == []
    print("✅ Flatten tests passed")


def test_json_operations() -> None:
    """Test JSON read/write."""
    test_data = {"test": "data", "number": 42}
    
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        temp_path = f.name
    
    try:
        write_json(temp_path, test_data)
        loaded = read_json(temp_path)
        assert loaded == test_data
        print("✅ JSON operations tests passed")
    finally:
        os.unlink(temp_path)


def test_password_hashing() -> None:
    """Test secure password hashing."""
    password = "test_password_123"
    hashed = hash_password(password)
    
    # Should verify correctly
    assert check_password(password, hashed)
    
    # Should reject wrong password
    assert not check_password("wrong_password", hashed)
    
    # Hashes should be different for same password
    hashed2 = hash_password(password)
    assert hashed != hashed2
    
    print("✅ Password hashing tests passed")


def test_stack() -> None:
    """Test stack operations."""
    stack = Stack()
    assert stack.is_empty()
    
    stack.push(1)
    stack.push(2)
    assert not stack.is_empty()
    assert stack.peek() == 2
    
    assert stack.pop() == 2
    assert stack.pop() == 1
    assert stack.is_empty()
    
    # Test empty stack error
    try:
        stack.pop()
        assert False, "Should have raised IndexError"
    except IndexError:
        pass
    
    print("✅ Stack tests passed")


def test_bank() -> None:
    """Test bank operations."""
    bank = Bank()
    
    # Create accounts
    bank.create("alice")
    bank.create("bob")
    
    # Deposit
    bank.deposit("alice", 100)
    assert bank.accounts["alice"] == 100
    
    # Withdraw
    bank.withdraw("alice", 30)
    assert bank.accounts["alice"] == 70
    
    # Transfer
    success = bank.transfer("alice", "bob", 20)
    assert success
    assert bank.accounts["alice"] == 50
    assert bank.accounts["bob"] == 20
    
    # Test insufficient funds
    try:
        bank.withdraw("alice", 100)
        assert False, "Should have raised ValueError"
    except ValueError as e:
        assert "Insufficient funds" in str(e)
    
    print("✅ Bank tests passed")


def test_user_manager() -> None:
    """Test user management."""
    manager = UserManager()
    
    # Add user
    manager.add("testuser", "password123")
    
    # Login success
    assert manager.login("testuser", "password123")
    
    # Login failure
    assert not manager.login("testuser", "wrong")
    assert not manager.login("nonexistent", "password")
    
    # Duplicate user
    try:
        manager.add("testuser", "another")
        assert False, "Should have raised ValueError"
    except ValueError as e:
        assert "already exists" in str(e)
    
    # Get all users (without passwords)
    all_users = manager.all()
    assert "testuser" in all_users
    assert "password_hash" not in all_users["testuser"]
    
    print("✅ User manager tests passed")


def test_cache() -> None:
    """Test cache operations."""
    cache = Cache()
    
    # Set and get
    cache.set("key1", "value1")
    assert cache.get("key1") == "value1"
    
    # Non-existent key
    assert cache.get("nonexistent") is None
    
    # Overwrite
    cache.set("key1", "newvalue")
    assert cache.get("key1") == "newvalue"
    
    print("✅ Cache tests passed")


def test_threads() -> None:
    """Test thread safety."""
    global counter
    counter = 0
    
    result = run_threads()
    assert result == 4000  # 4 threads × 1000 increments each
    print("✅ Thread tests passed")


async def test_async() -> None:
    """Test async operations."""
    result = await process()
    assert result == "ok"
    print("✅ Async tests passed")


def run_original_buggy() -> None:
    """Run original buggy version to confirm it crashes."""
    import subprocess
    original_path = os.path.join(os.path.dirname(__file__), 'projects/debugging-challenge/src/original_buggy.py')
    
    result = subprocess.run(
        [sys.executable, original_path],
        capture_output=True,
        text=True
    )
    
    # Original should crash
    assert result.returncode != 0
    assert "ZeroDivisionError" in result.stderr
    print("✅ Original buggy version confirmed to crash")


def run_fixed_version() -> None:
    """Run fixed version to confirm it works."""
    import subprocess
    fixed_path = os.path.join(os.path.dirname(__file__), 'projects/debugging-challenge/src/apocalypse_fixed.py')
    
    result = subprocess.run(
        [sys.executable, fixed_path],
        capture_output=True,
        text=True
    )
    
    # Fixed should run successfully
    assert result.returncode == 0
    assert "All tests passed" in result.stdout
    print("✅ Fixed version confirmed to run successfully")


def main() -> None:
    """Run all tests."""
    print("🧪 Running comprehensive test suite for apocalypse_fixed.py")
    print("=" * 60)
    
    # Run unit tests
    test_divide()
    test_slow_square()
    test_average()
    test_factorial()
    test_flatten()
    test_json_operations()
    test_password_hashing()
    test_stack()
    test_bank()
    test_user_manager()
    test_cache()
    test_threads()
    
    # Run async test
    asyncio.run(test_async())
    
    # Run integration tests
    run_original_buggy()
    run_fixed_version()
    
    print("=" * 60)
    print("🎉 ALL TESTS PASSED! The apocalypse has been averted.")
    print(f"📁 Project location: {os.path.join(os.path.dirname(__file__), 'projects/debugging-challenge')}")


if __name__ == "__main__":
    main()