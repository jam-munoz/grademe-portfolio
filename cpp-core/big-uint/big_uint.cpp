#include "big_uint.hpp"

static unsigned int toUint(const big_uint& value)
{
	const unsigned int max = static_cast<unsigned int>(-1);
	unsigned int res = 0;

	for (int i = 0; i < value.size(); i++)
	{
		unsigned int digit = value.digit(i) - '0';
		if (res > (max - digit) / 10)
			return (max);
		res = res * 10 + digit;
	}
	return (res);
}

big_uint::big_uint() : length(1)
{
	digits[0] = '0';
}

big_uint::big_uint(unsigned int value) : length(0)
{
	char reversed[20];
	int n = 0;

	do
	{
		reversed[n++] = static_cast<char>('0' + value % 10);
		value /= 10;
	} while (value > 0);
	while (n > 0)
		digits[length++] = reversed[--n];
}

big_uint::big_uint(const big_uint& other) : length(0)
{
	*this = other;
}

big_uint::~big_uint() {}

big_uint& big_uint::operator=(const big_uint& other)
{
	length = other.length;
	for (int i = 0; i < length; i++)
		digits[i] = other.digits[i];
	return (*this);
}

int big_uint::size() const
{
	return (length);
}

char big_uint::digit(int index) const
{
	return (digits[index]);
}

big_uint big_uint::operator+(const big_uint& other) const
{
	big_uint result;
	char reversed[capacity];
	int i = length;
	int j = other.length;
	int carry = 0;
	int n = 0;

	while ((i > 0 || j > 0 || carry != 0) && n < capacity)
	{
		int sum = carry;
		if (i > 0)
			sum += digits[--i] - '0';
		if (j > 0)
			sum += other.digits[--j] - '0';
		reversed[n++] = static_cast<char>('0' + sum % 10);
		carry = sum / 10;
	}
	result.length = n;
	for (int k = 0; k < n; k++)
		result.digits[k] = reversed[n - 1 - k];
	return (result);
}

big_uint& big_uint::operator+=(const big_uint& other)
{
	return (*this = *this + other);
}

big_uint& big_uint::operator++()
{
	return (*this += big_uint(1));
}

big_uint big_uint::operator++(int)
{
	big_uint old(*this);
	++(*this);
	return (old);
}

big_uint big_uint::operator<<(unsigned int n) const
{
	big_uint result(*this);

	if (length == 1 && digits[0] == '0')
		return (result);
	for (unsigned int i = 0; i < n && result.length < capacity; i++)
		result.digits[result.length++] = '0';
	return (result);
}

big_uint big_uint::operator>>(unsigned int n) const
{
	big_uint result(*this);

	if (n >= static_cast<unsigned int>(length))
		return (big_uint());
	result.length -= n;
	return (result);
}

big_uint& big_uint::operator<<=(unsigned int n)
{
	return (*this = *this << n);
}

big_uint& big_uint::operator>>=(unsigned int n)
{
	return (*this = *this >> n);
}

big_uint big_uint::operator<<(const big_uint& other) const
{
	return (*this << toUint(other));
}

big_uint big_uint::operator>>(const big_uint& other) const
{
	return (*this >> toUint(other));
}

big_uint& big_uint::operator<<=(const big_uint& other)
{
	return (*this <<= toUint(other));
}

big_uint& big_uint::operator>>=(const big_uint& other)
{
	return (*this >>= toUint(other));
}

bool big_uint::operator<(const big_uint& other) const
{
	if (length != other.length)
		return (length < other.length);
	for (int i = 0; i < length; i++)
	{
		if (digits[i] != other.digits[i])
			return (digits[i] < other.digits[i]);
	}
	return (false);
}

bool big_uint::operator>(const big_uint& other) const
{
	return (other < *this);
}

bool big_uint::operator<=(const big_uint& other) const
{
	return (!(other < *this));
}

bool big_uint::operator>=(const big_uint& other) const
{
	return (!(*this < other));
}

bool big_uint::operator==(const big_uint& other) const
{
	return (!(*this < other) && !(other < *this));
}

bool big_uint::operator!=(const big_uint& other) const
{
	return (*this < other || other < *this);
}

std::ostream& operator<<(std::ostream& out, const big_uint& value)
{
	for (int i = 0; i < value.size(); i++)
		out << value.digit(i);
	return (out);
}