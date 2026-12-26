import Std.Tactic

/-!
Two occurrence cuts can refer to the same gate even when their label sets differ.
We formalize the record collision argument and the converse agreement count.
The circuit semantics, padding and the supply of evaluation words are premises.
-/

namespace BandFormula

open Classical

variable {I A M G : Type}

noncomputable def cnt (xs : List I) (p : I → Prop) : Nat :=
  (xs.filter (fun i => decide (p i))).length

theorem cnt_le (xs : List I) (p q : I → Prop) (h : ∀ i, p i → q i) :
    cnt xs p ≤ cnt xs q := by
  induction xs with
  | nil => simp [cnt]
  | cons i xs ih =>
    unfold cnt at *
    have hp := h i
    by_cases a : p i <;> by_cases b : q i <;>
      simp [a, b] at * <;> omega

theorem total (xs : List I) (p : I → Prop) :
    cnt xs p + cnt xs (fun i => ¬p i) = xs.length := by
  induction xs with
  | nil => simp [cnt]
  | cons i xs ih =>
    unfold cnt at *
    by_cases a : p i <;> simp [a] at * <;> omega

theorem cover (xs : List I) (p q : I → Prop) (h : ∀ i, p i ∨ q i) :
    cnt xs p + cnt xs q = xs.length + cnt xs (fun i => p i ∧ q i) := by
  induction xs with
  | nil => simp [cnt]
  | cons i xs ih =>
    unfold cnt at *
    have hp := h i
    by_cases a : p i <;> by_cases b : q i <;>
      simp [a, b] at * <;> omega

-- A position contributes zero, one or two distinct live bits after a splice.
theorem union_bits (xs : List I) (p q eq : I → Prop) :
    cnt xs (fun i => p i ∨ q i) + cnt xs (fun i => p i ∧ q i ∧ ¬ eq i)
      + cnt xs (fun i => p i ∧ q i ∧ eq i) = cnt xs p + cnt xs q := by
  induction xs with
  | nil => simp [cnt]
  | cons i xs ih =>
    unfold cnt at *
    by_cases a : p i <;> by_cases b : q i <;> by_cases c : eq i <;>
      simp [a,b,c] at * <;> omega

structure Split (I G : Type) where
  gate : G
  below : I → Prop
  other : I → Prop
  mark : I → Prop

def Valid (xs : List I) (d k : Nat) (s : Split I G) : Prop :=
  (∀ i, s.below i ∨ s.other i) ∧
  3*d ≤ cnt xs s.below ∧ cnt xs s.below ≤ 6*d ∧
  cnt xs (fun i => s.below i ∧ s.other i) ≤ k ∧
  (∀ i, s.mark i → s.below i ∧ s.other i) ∧
  cnt xs s.mark = cnt xs (fun i => s.below i ∧ s.other i) - d

def Same (c : M → I → A) (f : M → Split I G) (u v : M) : Prop :=
  (f u).gate = (f v).gate ∧ (f u).mark = (f v).mark ∧
  (∀ i, (f u).mark i → c u i = c v i)

theorem Same.flip {c : M → I → A} {f : M → Split I G} {u v : M}
    (h : Same c f u v) : Same c f v u := by
  refine ⟨h.1.symm, h.2.1.symm, fun i hi => (h.2.2 i ?_).symm⟩
  rwa [h.2.1]

noncomputable def Extras (xs : List I) (c : M → I → A) (f : M → Split I G) (u v : M) : Nat :=
  cnt xs (fun i => (f u).below i ∧ (f v).other i ∧ ¬ c u i = c v i)

noncomputable def Bits (xs : List I) (c : M → I → A) (f : M → Split I G) (u v : M) : Nat :=
  cnt xs (fun i => (f u).below i ∨ (f v).other i) + Extras xs c f u v

-- Correctness on a mixed support that fits the budget. The public bits
-- come from the two examples. A missing label must always cause rejection.
def Sound (xs : List I) (d k : Nat) (c : M → I → A) (f : M → Split I G) : Prop :=
  ∀ u v, (f u).gate = (f v).gate →
    Bits xs c f u v ≤ xs.length + min k d →
    (∀ i, (f u).below i ∨ (f v).other i) ∧
    (Extras xs c f u v ≤ d → ∃ w,
      (∀ i, ¬ (f v).other i → c u i = c w i) ∧
      (∀ i, ¬ (f u).below i → c v i = c w i))

def Determines (xs : List I) (d : Nat) (c : M → I → A) : Prop :=
  ∀ u v, d ≤ cnt xs (fun i => c u i = c v i) → u = v

theorem ordered {xs : List I} {d k : Nat} {c : M → I → A} {f : M → Split I G}
    (len : xs.length = 8*d) (bound : k ≤ 2*d)
    (det : Determines xs d c) (valid : ∀ z, Valid xs d k (f z))
    (sound : Sound xs d k c f) (u v : M) (recEq : Same c f u v)
    (ord : cnt xs (f u).below ≤ cnt xs (f v).below) : u = v := by
  obtain ⟨_, _, hi, _, mu, _⟩ := valid u
  obtain ⟨cov, lo, _, cap, mv, size⟩ := valid v
  have both := cover xs _ _ cov
  have marked : ∀ i, (f v).mark i →
      (f u).below i ∧ (f v).other i ∧ c u i = c v i := by
    intro i h
    have hu : (f u).mark i := by rwa [recEq.2.1]
    exact ⟨(mu i hu).1, (mv i h).2, recEq.2.2 i hu⟩
  have hmark := cnt_le xs _ _ marked
  have union := union_bits xs (f u).below (f v).other (fun i => c u i = c v i)
  have cheap : Bits xs c f u v ≤ xs.length + min k d := by
    unfold Bits Extras
    rcases Nat.le_total k d with w|w
    · rw [Nat.min_eq_left w]
      omega
    · rw [Nat.min_eq_right w]
      omega
  obtain ⟨full, decode⟩ := sound u v recEq.1 cheap
  have exactCnt : cnt xs (fun i => (f u).below i ∨ (f v).other i) = xs.length := by
    simp [cnt, full]
  unfold Bits at cheap
  obtain ⟨w, hu, hv⟩ := decode (by omega)
  have left := cnt_le xs _ _ hu
  have right := cnt_le xs _ _ hv
  have lc := total xs (f v).other
  have rc := total xs (f u).below
  exact (det u w (by omega)).trans (det v w (by omega)).symm

theorem record_injective {xs : List I} {d k : Nat} {c : M → I → A} {f : M → Split I G}
    (len : xs.length = 8*d) (bound : k ≤ 2*d)
    (det : Determines xs d c) (valid : ∀ z, Valid xs d k (f z))
    (sound : Sound xs d k c f) (u v : M) (h : Same c f u v) : u = v := by
  rcases Nat.le_total (cnt xs (f u).below) (cnt xs (f v).below) with hle|hle
  · exact ordered len bound det valid sound u v h hle
  · exact (ordered len bound det valid sound v u h.flip hle).symm

-- In a narrow interval, extra bits spent on differing message coordinates
-- and shared evaluations compete for the same budget.
theorem agreement {xs : List I} {d k H e : Nat} {c : M → I → A}
    (len : xs.length = d + k + e) (checks : H ≤ k + e)
    (det : Determines xs d c) (u v : M)
    (cost : cnt xs (fun i => ¬ c u i = c v i) ≤ H) : u = v := by
  have h := total xs (fun i => c u i = c v i)
  exact det u v (by omega)

#print axioms record_injective
#print axioms agreement

end BandFormula
