class Solution {
public:
    long long subArrayRanges(vector<int>& nums) {

        long long total=0;
        int n=nums.size();

        for(int i=0;i<n;i++)
        {
            int mini=nums[i];
            int maxi=nums[i];

            for(int j=i;j<n;j++)
            {
            maxi=max(maxi,nums[j]);
            mini=min(mini,nums[j]);
            total+=(long long)maxi-mini;
            }
        }
        
        return total;
    }
};