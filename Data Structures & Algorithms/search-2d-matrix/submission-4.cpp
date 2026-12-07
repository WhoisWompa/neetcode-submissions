class Solution {
public:
    bool searchMatrix(vector<vector<int>>& matrix, int target) {
        int m = matrix.size();
        int n = matrix[0].size(); 
        int highRow = m;
        int loRow = 0;
        bool ok = 0;

        while (highRow > loRow+1){
            
          
            int mid = highRow + loRow >> 1;
            if (matrix[mid][0] <= target && matrix[mid][n-1] >= target){
                
                int HighCol = n;
                int loCol = 0;
                ok |= (matrix[mid][loCol] == target);
                ok |= (matrix[mid][HighCol-1] == target);
                while (HighCol > loCol + 1){
                    int midCol = HighCol + loCol >> 1;
                    if (matrix[mid][midCol] > target){
                        HighCol = midCol;
                    }
                    else loCol = midCol;
                    ok |= (matrix[mid][midCol] == target);
                }
                ok |= (matrix[mid][loCol] == target);
                if (HighCol < n) {
                    ok |= (matrix[mid][HighCol] == target);
                }
                break;
            }
            else{
                if (matrix[mid][0] > target){
                    highRow = mid;
                }
                else loRow = mid;
                cout << "New hi = " << highRow << "\n";
                cout << "New low = " << loRow << "\n";

            }
        }

        cout << "Tesst" << endl;
        cout << "ok is " << ok << endl;


        int HighCol = n;
        int loCol = 0;
        ok |= (matrix[0][loCol] == target);
        ok |= (matrix[0][HighCol-1] == target);
        while (HighCol > loCol + 1){
            int midCol = HighCol + loCol >> 1;
            if (matrix[0][midCol] > target){
                HighCol = midCol;
            }
            else loCol = midCol;
            ok |= (matrix[0][midCol] == target);
        }
        ok |= (matrix[0][loCol] == target);
        if (HighCol < n) {
            ok |= matrix[0][HighCol] == target;
            }
        

        return ok;
    }
};
