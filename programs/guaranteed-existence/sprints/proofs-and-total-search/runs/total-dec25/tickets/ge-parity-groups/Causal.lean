import Counting

/-! Deterministic causal decoders. The next tag is chosen before its
answer becomes available. Short paths can repeat a previous observation. -/

namespace GroupsBound
open Residual Finset
variable {t n : ℕ} {w : Tag t} {Z : List (Tag t)} {x : Input t}

inductive Tree (t : ℕ) : ℕ → Type
  | leaf (answer : Tag t) : Tree t 0
  | ask {n : ℕ} (z : Tag t) (branch : (Fin t → Q) → Tree t n) : Tree t (n+1)

def run : {n : ℕ} → Tree t n → Input t → Tag t
  | _, .leaf u, _ => u
  | _, .ask z branch, y => run (branch (readAt y z)) y

theorem defeat {k : ℕ} (tree : Tree t n) (empty : EmptyHull w Z x)
    (two : 2 ≤ k) (room : k + Z.length + n ≤ t)
    (small : 2^(Z.length+n-1) * 3^k < 4^k) :
    ∃ y, Same w Z x y ∧ ¬ Valid y (run tree y) := by
  induction tree generalizing x Z with
  | leaf u =>
    by_cases old : u ∈ hull w Z
    · exact ⟨x,⟨rfl,fun _ _ => rfl⟩,empty u old⟩
    have out : ∀ v ∈ ({u} : Finset (Tag t)), v ∉ hull w Z := by simpa using old
    obtain ⟨y,hy,bad⟩ := avoid (k := 1) x {u} out (by omega) (by simp)
    exact ⟨y,hy,bad u (mem_singleton_self u)⟩
  | @ask n z branch ih =>
    have le : 2^Z.length ≤ (2:ℕ)^(Z.length+(n+1)-1) :=
      Nat.pow_le_pow_right (by decide) (by omega)
    obtain ⟨y,hy,bad⟩ := extend (k := k) x empty z (by omega)
      (lt_of_le_of_lt (Nat.mul_le_mul_right _ le) small)
    have len : (z::Z).length+n = Z.length+(n+1) := by simp; omega
    obtain ⟨p,hp,fail⟩ := ih (readAt y z) bad (by omega) (by rw [len]; exact small)
    refine ⟨p,hy.trans hp.tail,?_⟩
    rw [run,← hp.head]
    exact fail

theorem tree_bound (tree : Tree t n) (len : Z.length = 2) (empty : EmptyHull w Z x)
    (correct : ∀ y, Same w Z x y → Valid y (run tree y)) :
    4^(t-n-2) ≤ 2^(n+1) * 3^(t-n-2) := by
  by_contra! small
  let k := t-n-2
  have two : 2 ≤ k := by
    have le : 2 ≤ (2:ℕ)^(n+1) := by
      have h : (2:ℕ)^1 ≤ 2^(n+1) := Nat.pow_le_pow_right (by decide) (by omega)
      exact h
    change 2^(n+1)*3^k < 4^k at small
    by_cases kl : 2 ≤ k
    · exact kl
    have alt : k = 0 ∨ k = 1 := by omega
    rcases alt with e | e
    · rw [e,pow_zero,pow_zero,mul_one] at small; omega
    · rw [e,pow_one,pow_one] at small; omega
  have room : k + Z.length + n ≤ t := by unfold k at *; omega
  have size : Z.length+n-1 = n+1 := by omega
  obtain ⟨y,h,bad⟩ := defeat tree empty two room (by rw [size]; exact small)
  exact bad (correct y h)

theorem linear (bound : 4^(t-n-2) ≤ 2^(n+1) * 3^(t-n-2)) : 2*t ≤ 7*n+8 := by
  by_contra! large
  let k := t-n-2
  let h := n+1
  let r := k*2 - 5*h
  have size : k*2 = 5*h + r := by unfold r k h; omega
  have less : ((2:ℕ)^h * 3^k)^2 < (4^k)^2 := by
    rw [mul_pow,← pow_mul,← pow_mul,← pow_mul,size,Nat.mul_comm h 2,pow_mul,
      pow_add 3,pow_add 4,pow_mul 3,pow_mul 4,← mul_assoc,← mul_pow]
    have a : (2^2*3^5:ℕ)^h < (4^5)^h := Nat.pow_lt_pow_left (by decide) (by unfold h; omega)
    have b : (3:ℕ)^r ≤ 4^r := Nat.pow_le_pow_left (by decide) r
    exact lt_of_lt_of_le (Nat.mul_lt_mul_of_pos_right a (Nat.pow_pos (by decide)))
      (Nat.mul_le_mul_left _ b)
  exact not_le_of_gt less (Nat.pow_le_pow_left bound 2)

#print axioms GroupsBound.tree_bound
#print axioms GroupsBound.linear
end GroupsBound
