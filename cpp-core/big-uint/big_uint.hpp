#ifndef BIG_UINT_HPP
#define BIG_UINT_HPP

#include <iostream>
#include <string>

class big_uint
{
private:
	static const int capacity = 1000;
	char digits[capacity];
	int length;

public:
	big_uint();
	big_uint(unsigned int value);
	big_uint(const big_uint& other);
	~big_uint();
	big_uint& operator=(const big_uint& other);

	int size() const;
	char digit(int index) const;

	big_uint operator+(const big_uint& other) const;
	big_uint& operator+=(const big_uint& other);
	big_uint& operator++();
	big_uint operator++(int);

	big_uint operator<<(unsigned int n) const;
	big_uint operator>>(unsigned int n) const;
	big_uint& operator<<=(unsigned int n);
	big_uint& operator>>=(unsigned int n);
	big_uint operator<<(const big_uint& other) const;
	big_uint operator>>(const big_uint& other) const;
	big_uint& operator<<=(const big_uint& other);
	big_uint& operator>>=(const big_uint& other);

	bool operator==(const big_uint& other) const;
	bool operator!=(const big_uint& other) const;
	bool operator<(const big_uint& other) const;
	bool operator>(const big_uint& other) const;
	bool operator<=(const big_uint& other) const;
	bool operator>=(const big_uint& other) const;
};

std::ostream& operator<<(std::ostream& out, const big_uint& value);

#endif