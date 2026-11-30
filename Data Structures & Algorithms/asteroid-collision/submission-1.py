class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack: List[int] = []

        for curr_ast in asteroids:
            curr_intact = True

            while curr_intact and stack and stack[-1] > 0 and curr_ast < 0:
                prev_ast = stack[-1]
                
                if prev_ast < -curr_ast: # Prev smaller than curr
                    stack.pop()
                    continue
                elif prev_ast == -curr_ast: # Equal oppostie
                    stack.pop()
                curr_intact = False
                
                

            if curr_intact:
                stack.append(curr_ast)

        return stack