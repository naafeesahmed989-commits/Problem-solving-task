class Solution(object):
    def mergeArrays(self, nums1, nums2):
        new_list = []
        i = 0
        j = 0

        while i < len(nums1) and j < len(nums2):

            if nums1[i][0] == nums2[j][0]:
                new_list.append([nums1[i][0], nums1[i][1] + nums2[j][1]])
                i += 1
                j += 1

            elif nums1[i][0] < nums2[j][0]:
                new_list.append(nums1[i])
                i += 1

            else:
                new_list.append(nums2[j])
                j += 1

        
        while i < len(nums1):
            new_list.append(nums1[i])
            i += 1

        
        while j < len(nums2):
            new_list.append(nums2[j])
            j += 1

        return new_list