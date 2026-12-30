import Branches
import Ranks
import Estimate

/-! The finite grid and the statement of the column bound.
A selector of a branch is a Boolean. All record values may lie in any type
with decidable equality. The application has three values. -/
namespace ColumnCheck
open Finset ColumnBits ColumnRanks ColumnEstimate
noncomputable section

abbrev Word (a q : ℕ) := Fin a → Fin (q+1)
abbrev Label (q : ℕ) := ↥(Ioc 0 q)
variable {a q : ℕ}

def readAt (u : Word a q) (i : ℕ) : ℕ := if h : i < a then (u ⟨i,h⟩).val else 0

def binary (w : ℕ → ℕ) (j n : ℕ) : ℕ :=
  ∑ i ∈ range n, if w i < j then 2^i else 0

theorem bound (w : ℕ → ℕ) (j n : ℕ) : binary w j n < 2^n := by
  induction n with
  | zero => simp [binary]
  | succ n ih =>
    unfold binary at *
    rw [sum_range_succ, pow_succ]
    split <;> omega

theorem unique (w z : ℕ → ℕ) (j n : ℕ) (e : binary w j n = binary z j n) :
    ∀ i < n, (w i < j ↔ z i < j) := by
  induction n with
  | zero => simp
  | succ n ih =>
    change (∑ i ∈ range (n+1), if w i < j then 2^i else 0) =
      ∑ i ∈ range (n+1), if z i < j then 2^i else 0 at e
    rw [sum_range_succ, sum_range_succ] at e
    change binary w j n + (if w n < j then 2^n else 0) =
      binary z j n + (if z n < j then 2^n else 0) at e
    have v := bound w j n
    have v' := bound z j n
    have step : (w n < j ↔ z n < j) ∧ binary w j n = binary z j n := by
      split_ifs at e <;> omega
    intro i hi
    rcases Nat.eq_or_lt_of_le (Nat.le_of_lt_succ hi) with rfl|lt
    · exact step.1
    · exact ih step.2 i lt

def L (j : ℕ) (u : Word a q) : ℝ := binary (readAt u) j a

theorem magnitude (F : Finset (Word a q)) {b : ℕ}
    (h : potential q L F ≤ 2^b) :
    F.card ≤ 2^b ∧ F.card ≤ (a+b).choose a := by
  apply grid a q b F readAt L _ _ _ h
  · intro u _ i hi
    simpa [readAt, hi] using Nat.le_of_lt_succ (u ⟨i,hi⟩).isLt
  · intro u _ v _ eq
    funext i
    exact Fin.ext (by simpa [readAt, i.isLt] using eq i.val i.isLt)
  · intro u _ v _ i hi j hj e
    have bits := unique (readAt u) (readAt v) j a
      (Nat.cast_injective (R := ℝ) e) i hi
    exact (not_lt.mpr (mem_Ioc.mp hj).2) (bits.mp (mem_Ioc.mp hj).1)

variable {G : ℕ} {S : Type*} [DecidableEq S]

def record (s : Fin G → Word a q → S) (E : Finset (Fin G)) (u : Word a q) :=
  fun i : ↥E => s i.val u

/-- Spanning suffices. No independence of the masked matrices is needed. -/
theorem columns (ha : 0 < a)
    (s : Fin G → Word a q → S) (E : Finset (Fin G))
    (x y : Factors (Fin G) (Label q) (Word a q))
    (dis : ∀ i j u, x (i, false) j u * x (i, true) j u = 0)
    (kill : ∀ (p : Fin G × Bool) k v j u,
      s p.1 u = s p.1 v → y p k v * x p j u = 0)
    (total : ∀ k v j u, (∑ i, gate x y i k v j u) =
      if k = j then L j.val u - L j.val v else 0)
    (spans : ∀ i, mask (gate x y i) ∈
      Submodule.span ℝ ((fun i => mask (gate x y i)) '' (E : Set (Fin G)))) :
    (8:ℝ) * ↑(G - E.card) ≥
      (a:ℝ) * (((q:ℝ)+1)*2^(-entropy (record s E)/a)-1) := by
  obtain ⟨u, mass⟩ := largest (record s E)
  let F := cell (record s E) u
  have fiber (i) (hi : i ∈ E) (v) (hv : v ∈ F) (w) (hw : w ∈ F) : s i v = s i w := by
    exact congrFun ((mem_filter.mp hv).2.trans (mem_filter.mp hw).2.symm) ⟨i, hi⟩
  have diag (j : Label q) (v w : Word a q) :
      (∑ i, gate x y i j w j v) = L j.val v - L j.val w := by
    simpa using total j w j v
  obtain ⟨b, cost, cap⟩ := budget E F s x y (fun j => L j.val) dis kill diag spans fiber
  rw [Fintype.card_fin] at cost
  have root : potential q L F ≤ 2^(2*(G-E.card)) := by
    unfold potential weight
    rw [prod_subtype (Ioc 0 q) (p := fun j => j ∈ Ioc 0 q) (fun _ => Iff.rfl)]
    calc
      _ ≤ ∏ j, 2^(b j) := prod_le_prod (fun _ _ => Nat.zero_le _) (fun j _ => cap j)
      _ ≤ _ := by
        rw [prod_pow_eq_pow_sum]
        exact Nat.pow_le_pow_right (by decide) cost
  obtain ⟨bits, stars⟩ := magnitude F root
  have count : Fintype.card (Word a q) = (q+1)^a := by
    simp [Word, Fintype.card_fun]
  rw [count] at mass
  push_cast at mass
  exact conclusion a q (G-E.card) F.card _ ha mass bits stars

#print axioms bound
#print axioms unique
#print axioms magnitude
#print axioms columns
end
end ColumnCheck
