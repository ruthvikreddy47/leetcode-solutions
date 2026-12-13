class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        m_left, m_right = 0, len(matrix) - 1

        while m_left <= m_right:
            m_mid = (m_left + m_right) // 2

            if matrix[m_mid][0] > target:
                m_right = m_mid - 1
            elif matrix[m_mid][-1] < target:
                m_left = m_mid + 1
            else:
                arr = matrix[m_mid]
                left, right = 0, len(arr) - 1

                while left <= right:
                    mid = (left + right) // 2

                    if arr[mid] == target:
                        return True
                    elif arr[mid] > target:
                        right = mid - 1
                    else:
                        left = mid + 1
                return False

        return False
        
        