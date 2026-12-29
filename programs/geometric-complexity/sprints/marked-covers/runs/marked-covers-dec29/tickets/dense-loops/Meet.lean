import Std

/- One-based positions, zero-based layers. Even layers interchange (1,2),
   (3,4), ... . The formula for the turning point includes the idle step. -/
namespace DenseLoops

def next (n t p : Int) : Int :=
  if p % 2 ≠ t % 2 then (if p < n then p + 1 else p)
  else (if 1 < p then p - 1 else p)

def pos (n i t : Int) : Int :=
  if i % 2 = 1 then (if i + t ≤ n then i + t else 2*n + 1 - i - t)
  else (if t < i then i - t else t - i + 1)

theorem start (n i : Int) (hi : 1 ≤ i) (hn : i ≤ n) : pos n i 0 = i := by
  unfold pos
  omega

theorem advance (n i t : Int) (hi : 1 ≤ i) (hn : i ≤ n) (ht : 0 ≤ t) (hl : t < n) :
    next n t (pos n i t) = pos n i (t + 1) := by
  unfold next pos
  omega

theorem finish (n i : Int) (hi : 1 ≤ i) (hn : i ≤ n) : pos n i n = n + 1 - i := by
  unfold pos
  omega

def leftOf (t p q : Int) : Prop := q = p + 1 ∧ p % 2 ≠ t % 2

def meeting (n i j : Int) : Int :=
  (if i % 2 = 1 then
    (if j % 2 = 1 then 2*n - i - j else j - i - 1)
   else
    (if j % 2 = 1 then 2*n + i - j - 1 else i + j - 2)) / 2

theorem occurs (n i j : Int) (hi : 1 ≤ i) (hj : i < j) (hn : j ≤ n) :
    0 ≤ meeting n i j ∧ meeting n i j < n := by
  unfold meeting
  omega

theorem unique (n i j t : Int) (hi : 1 ≤ i) (hj : i < j) (hn : j ≤ n)
    (ht : 0 ≤ t) (hl : t < n) :
    (leftOf t (pos n i t) (pos n j t) ↔ t = meeting n i j) ∧
    ¬ leftOf t (pos n j t) (pos n i t) := by
  unfold leftOf pos meeting
  omega

#print axioms start
#print axioms advance
#print axioms finish
#print axioms occurs
#print axioms unique

end DenseLoops
