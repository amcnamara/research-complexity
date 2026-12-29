import Std

/-!
Discrete gluing and accounting for collar.md. A generator acts from its
inner marking to its outer marking. The geometric block identifications
and the cost assigned to each block are hypotheses of this calculation.
-/
namespace UniformSlope

def meshCost (m : Nat) : Nat :=
  if m ≤ 4 then 48
  else
    let w := max 4 (m / 2)
    16*m + 32*w + meshCost w
termination_by m
decreasing_by omega

theorem meshBound (m : Nat) (hm : 4 ≤ m) : meshCost m ≤ 64*m := by
  induction m using Nat.strongRecOn with
  | ind m ih =>
    rw [meshCost]
    split
    · omega
    · dsimp only
      by_cases h : m < 8
      · have e : max 4 (m/2) = 4 := by omega
        have b : meshCost 4 = 48 := by rw [meshCost]; decide
        rw [e, b]
        omega
      · have b := ih (max 4 (m/2)) (by omega) (by omega)
        omega

abbrev Pair := Int × Int
abbrev Gen := Int → Pair → Pair

def upper (s : Int) (p : Pair) : Pair := (p.1 + s*p.2, p.2)
def lower (s : Int) (p : Pair) : Pair := (p.1, p.2 + s*p.1)

def act : List (Pair → Pair) → Pair → Pair
  | [], p => p
  | f :: fs, p => f (act fs p)

theorem appendAct (xs ys : List (Pair → Pair)) (p : Pair) :
    act (xs ++ ys) p = act xs (act ys p) := by
  induction xs <;> simp_all [act]

def block (g : Gen) (a : Int) := List.replicate a.natAbs (g a.sign)

theorem blockAct (g : Gen)
    (zero : ∀ p, g 0 p = p)
    (add : ∀ a b p, g a (g b p) = g (a + b) p)
    (a : Int) (p : Pair) :
    act (block g a) p = g a p := by
  have h : ∀ n : Nat, act (List.replicate n (g a.sign)) p = g (a.sign * n) p := by
    intro n
    induction n with
    | zero => simp [act, zero]
    | succ n ih =>
      rw [List.replicate_succ, act, ih, add]
      simp [Int.mul_add, Int.add_comm]
  unfold block
  rw [h, Int.sign_mul_natAbs]

def word (q k : Int) := block lower (-k) ++ block upper q

theorem totalBound (m : Nat) (hm : 4 ≤ m) (q k : Int) :
    meshCost m + 192 * (word q k).length ≤ 64*m + 192 * (q.natAbs + k.natAbs) := by
  have bound := meshBound m hm
  simp only [word, block, List.length_append, List.length_replicate, Int.natAbs_neg]
  omega

/-- Apply the swap to the core, followed by the signed list. -/
def attach (q k : Int) (x : Pair) := act (word q k) (x.2, x.1)

theorem columns (q k a b : Int) :
    attach q k (a,b) = (q*a+b, a-k*(q*a+b)) := by
  have up := blockAct upper (by simp [upper]) (by
    intro x y p
    simp [upper, Int.add_mul, Int.add_assoc, Int.add_comm, Int.add_left_comm])
  have lo := blockAct lower (by simp [lower]) (by
    intro x y p
    simp [lower, Int.add_mul, Int.add_assoc, Int.add_comm, Int.add_left_comm])
  unfold attach word
  rw [appendAct, up, lo]
  dsimp [upper, lower]
  rw [Int.add_comm b, Int.neg_mul, Int.sub_eq_add_neg]

/-- The integral cochain reconstructed by the check has these periods.
Its coefficient is zero on the attaching meridian and one on the parallel. -/
theorem periods (q k a b : Int) :
    let y := attach q k (a,b)
    (1-q*k)*y.1 - q*y.2 = b ∧ y.2 + k*y.1 = a := by
  rw [columns]
  dsimp
  simp only [Int.sub_mul, Int.mul_sub, Int.one_mul, Int.mul_assoc]
  omega

theorem inverse (q k x y : Int) :
    attach q k (y + k*x, (1-q*k)*x - q*y) = (x,y) := by
  rw [columns]
  have e : q * (y + k*x) + ((1-q*k)*x - q*y) = x := by
    simp only [Int.mul_add, Int.sub_mul, Int.one_mul, Int.mul_assoc]
    omega
  rw [e, Int.add_sub_cancel]

#print axioms meshBound
#print axioms blockAct
#print axioms totalBound
#print axioms columns
#print axioms periods
#print axioms inverse
end UniformSlope
