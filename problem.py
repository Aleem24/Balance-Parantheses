def generate_parantheses_pairs(n):
    def backtrack(current, open_bracket,close_bracket):

        """
        Recursive helper function to build valid parentheses combinations.
        Parameters:
        - current (str): Current string built so far.
        - open_count (int): Number of '(' used.
        - close_count (int): Number of ')' used.
        """

        #Base case: if the current string has 2*n characters, it's a valid combination
        if len(current) == 2 * n:
            print(current)
            return
            
                
        # Add an opening bracket if we still have '(' left to use
        if open_bracket < n:
            backtrack(current + '(', open_bracket + 1, close_bracket)

        # Add a closing bracket if it won't exceed the number of opening brackets
        if close_bracket < open_bracket:
            backtrack(current + ')', open_bracket, close_bracket + 1)

# Start the recursion with an empty string and 0 open/close counts
    backtrack("",0, 0)

generate_parantheses_pairs(3)