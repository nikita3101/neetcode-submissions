class Solution:
    def getSum(self, a: int, b: int) -> int:
        # 32-bit mask in hexadecimal (32 ones)
        mask = 0xFFFFFFFF
        
        # Loop until there is no carry left
        while (b & mask) > 0:
            # Carry contains common set bits of a and b, shifted left by 1
            carry = (a & b) << 1
            # Sum of bits where at least one of the bits is not set
            a = a ^ b
            b = carry
            
        # If a is negative in 32-bit signed representation (32nd bit is 1),
        # convert it back to Python's negative integer representation
        return (a & mask) if b > 0 else a
