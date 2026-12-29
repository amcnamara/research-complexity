import Mathlib.Tactic.Ring

/-! Fix a certificate and hidden address. Leaf masses use one common
denominator. A true node asks a query near that address. Other nodes
can also split the finite reply alphabet of a far query into two parts. -/

namespace OffsetTree

inductive Tree
  | leaf (accept : Bool) (source ref : ℕ)
  | node (near : Bool) (left right : Tree)

namespace Tree

def mass (useRef : Bool) : Tree → ℕ
  | .leaf _ p r => if useRef then r else p
  | .node _ l r => mass useRef l + mass useRef r

def wins (useRef : Bool) : Tree → ℕ
  | .leaf verdict p r => if verdict then (if useRef then r else p) else 0
  | .node _ l r => wins useRef l + wins useRef r

/-- Mass in the reference law stopped *before* the first near answer. -/
def stopped : Tree → ℕ
  | .leaf _ _ _ => 0
  | .node true l r => mass true l + mass true r
  | .node false l r => stopped l + stopped r

/-- Compare prefixes containing only completed far probes. No condition
is imposed inside the children of a near query. -/
def bounded : Tree → Prop
  | .leaf _ p r => p ≤ 4*r
  | .node true l r => mass false l + mass false r ≤ 4*(mass true l + mass true r)
  | .node false l r => bounded l ∧ bounded r

theorem wins_le (t : Tree) (a : Bool) : wins a t ≤ mass a t := by
  induction t with
  | leaf verdict p r => cases verdict <;> simp [wins, mass]
  | node _ _ _ il ir => exact Nat.add_le_add il ir

theorem firstHit (t : Tree) (sound : wins true t = 0) (h : bounded t) :
    wins false t ≤ 4*stopped t := by
  induction t with
  | leaf verdict p r =>
    cases verdict <;> simp [bounded, wins, stopped] at *
    omega
  | node near l r il ir =>
    cases near
    · simp only [wins] at sound ⊢
      have hl := il (by omega) h.1
      have hr := ir (by omega) h.2
      rw [stopped]
      omega
    · exact (wins_le _ false).trans h

end Tree

/-- r² ≤ 16 M Q(2Q+1)², Q=4n, R=2^16 n² r. -/
theorem convert (r M n : ℕ) (pos : 1 ≤ n)
    (cover : r^2 ≤ 16*M*(4*n)*(2*(4*n)+1)^2) :
    (2^16*n^2*r)^2 ≤ 2^45*M*n^7 := by
  have h : (2*(4*n)+1)^2 ≤ (9*n)^2 := Nat.pow_le_pow_left (by omega) _
  have b : r^2 ≤ 2^13*M*n^3 := calc
    _ ≤ _ := cover
    _ ≤ 16*M*(4*n)*(9*n)^2 := Nat.mul_le_mul_left _ h
    _ = 5184*(M*n^3) := by ring
    _ ≤ 2^13*(M*n^3) := Nat.mul_le_mul_right _ (by decide)
    _ = _ := by ring
  calc
    _ = (2^16*n^2)^2*r^2 := by ring
    _ ≤ _ := Nat.mul_le_mul_left _ b
    _ = _ := by ring

theorem bits (j m : ℕ)
    (budget : (2^(j^2))^2 ≤ 2^45*2^m*(2^j)^7) :
    2*j^2 ≤ 45+m+7*j := by
  rw [← pow_mul, ← pow_mul, ← pow_add, ← pow_add] at budget
  have h := (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp budget
  omega

/-- With at most 2^N initial hypotheses, two mistakes with rejection
fraction at least 1/3 leave at most half the earlier count. -/
theorem plurality (sizes : ℕ → ℕ) (N : ℕ) (cap : sizes 0 ≤ 2^N)
    (step : ∀ j, 3*sizes (j+1) ≤ 2*sizes j) :
    sizes (2*N+1) = 0 := by
  have bound (i : ℕ) : 2^i * sizes (2*i) ≤ sizes 0 := by
    induction i with
    | zero => simp
    | succ i ih =>
      have h := step (2*i)
      have g := step (2*i+1)
      have e : 2*sizes (2*(i+1)) ≤ sizes (2*i) := by
        rw [show 2*(i+1) = 2*i+1+1 by omega]
        omega
      rw [pow_succ, Nat.mul_assoc]
      exact (Nat.mul_le_mul_left _ e).trans ih
  have h := (bound N).trans cap
  have small : sizes (2*N) ≤ 1 := by simpa using h
  have := step (2*N)
  omega

#print axioms Tree.wins_le
#print axioms Tree.firstHit
#print axioms convert
#print axioms bits
#print axioms plurality
end OffsetTree
