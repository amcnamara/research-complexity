import Star

/-! A fixed tape specifies two predictions at each internal node, one
for each possible message. The encoder may choose after seeing the path. -/
noncomputable section
namespace UnitError

inductive PairTree : ℕ → Type where
  | stop : PairTree 0
  | branch {k : ℕ} (a b : Bool) (left right : PairTree k) : PairTree (k+1)

def score (b : Bool) : ℝ := if b then -1 else 1

/-- The next fair bit is false on the left and true on the right. -/
def best : {k : ℕ} → PairTree k → ℝ → ℝ → ℝ
  | _, .stop, x, y => max x y
  | _, .branch a b l r, x, y =>
    (best l (x + score a) (y + score b) + best r (x - score a) (y - score b))/2

def potential (x y : ℝ) := (x+y)/2 + (x-y)^2/24 + 3/2

lemma cover (x y : ℝ) : max x y ≤ potential x y := by
  unfold potential
  exact max_le (by nlinarith [sq_nonneg (x-y-6)]) (by nlinarith [sq_nonneg (x-y+6)])

lemma increase (x y : ℝ) (a b : Bool) :
    (potential (x+score a) (y+score b) + potential (x-score a) (y-score b))/2 ≤
    potential x y + 1/6 := by
  cases a <;> cases b <;> norm_num [potential, score] <;> nlinarith

theorem maxTree {k : ℕ} (t : PairTree k) (x y : ℝ) :
    best t x y ≤ potential x y + (k : ℝ)/6 := by
  induction t generalizing x y with
  | stop => simpa [best] using cover x y
  | branch a b l r ihl ihr =>
    rw [best]
    push_cast
    linarith only [increase x y a b, ihl (x+score a) (y+score b),
                    ihr (x-score a) (y-score b)]

theorem nine (t : PairTree 9) : best t 0 0 ≤ 3 := by
  have h := maxTree t 0 0
  norm_num [potential] at h
  linarith

theorem mixedNine {Ω : Type*} [Fintype Ω] (p : Law Ω) (t : Ω → PairTree 9)
    (e : ℝ) (accuracy : 9*(1-2*e) ≤ avg p (fun r => best (t r) 0 0)) :
    1/3 ≤ e := by
  have hi := mono p fun r => nine (t r)
  rw [const] at hi
  linarith

#print axioms maxTree
#print axioms nine
#print axioms mixedNine
end UnitError
