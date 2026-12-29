import Mathlib.Tactic.Tauto
import Mathlib.Tactic.Ring

namespace Cross

/-- The two diagonal inputs, two blank queries, and the crossed word. -/
structure Values where
  p : Prop
  q : Prop
  e : Prop
  f : Prop
  n : Prop

/-- A wire from the retained rows, a pure query wire monotone from
the blank to the second query, or a previously treated mixed wire. -/
def Input (x : Values) : Prop :=
  ((x.n ↔ x.p) ∧ (x.e ↔ x.p) ∧ (x.f ↔ x.q)) ∨
  ((x.n ↔ x.q) ∧ (x.e ↔ x.f) ∧ (x.e → x.q)) ∨
  ((x.p ↔ x.q) ∧ (x.p → x.n))

theorem high {x : Values} (hx : Input x) (p : x.p) (q : x.q) : x.n := by
  unfold Input at hx
  tauto

theorem and_step {x y : Values} (hx : Input x) (hy : Input y)
    (p : x.p ∧ y.p) (q : x.q ∧ y.q) : x.n ∧ y.n :=
  ⟨high hx p.1 q.1, high hy p.2 q.2⟩

theorem or_step {x y : Values} (hx : Input x) (hy : Input y)
    (p : x.p ∨ y.p) (q : x.q ∨ y.q)
    (erased : (x.e ∨ y.e) ↔ (x.f ∨ y.f)) : x.n ∨ y.n := by
  by_contra fall
  have onP {z : Values} (h : Input z) (low : ¬z.n) (on : z.p) : ¬z.q ∧ ¬z.e := by
    rcases h with d|d|d
    · exact (low (d.1.mpr on)).elim
    · exact ⟨fun a => low (d.1.mpr a), fun a => low (d.1.mpr (d.2.2 a))⟩
    · exact (low (d.2 on)).elim
  have onQ {z : Values} (h : Input z) (low : ¬z.n) (on : z.q) : ¬z.e ∧ z.f := by
    rcases h with d|d|d
    · exact ⟨fun a => low (d.1.mpr (d.2.1.mp a)), d.2.2.mpr on⟩
    · exact (low (d.1.mpr on)).elim
    · exact (low (d.2 (d.1.mpr on))).elim
  have nx : ¬x.n := fun h => fall (.inl h)
  have ny : ¬y.n := fun h => fall (.inr h)
  rcases p with l|r
  · obtain ⟨nq, ne⟩ := onP hx nx l
    obtain ⟨n, f⟩ := onQ hy ny (q.resolve_left nq)
    exact n ((erased.mpr (.inr f)).resolve_left ne)
  · obtain ⟨nq, ne⟩ := onP hy ny r
    obtain ⟨n, f⟩ := onQ hx nx (q.resolve_right nq)
    exact n ((erased.mpr (.inl f)).resolve_right ne)

/-- First difference of an actual producer word followed by the answer.
The bit property is needed only while all preceding digits agree. -/
theorem rise {a b : List Bool}
    (endpoints : a.length = b.length)
    (step : ∀ i : Nat, i < a.length →
       (∀ j : Nat, j < i → a[j]? = b[j]?) →
       a[i]? = some true → b[i]? = some true)
    (unequal : a ≠ b) :
    ∃ i : Nat, i < a.length ∧ (∀ j : Nat, j < i → a[j]? = b[j]?) ∧
      a[i]? = some false ∧ b[i]? = some true := by
  induction a generalizing b with
  | nil =>
    cases b <;> simp_all
  | cons x a ih =>
    cases b with
    | nil => simp at endpoints
    | cons y b =>
      by_cases he : x = y
      · subst y
        have ls : a.length = b.length := by simpa using endpoints
        have ne : a ≠ b := fun e => unequal (by rw [e])
        have next : ∀ i : Nat, i < a.length →
            (∀ j : Nat, j < i → a[j]? = b[j]?) →
            a[i]? = some true → b[i]? = some true := by
          intro i h eq t
          apply step (i+1) (by simpa using h) _ t
          intro j hj
          cases j with
          | zero => rfl
          | succ j => exact eq j (by omega)
        obtain ⟨i, hi, e, p, q⟩ := ih ls next ne
        refine ⟨i+1, by simpa using hi, ?_, p, q⟩
        intro j hj
        cases j with
        | zero => rfl
        | succ j => exact e j (by omega)
      · have s := step 0 (by simp) (by simp)
        have rise0 : x = false ∧ y = true := by
          cases x <;> cases y <;> simp at s he ⊢
        exact ⟨0, by simp, by simp, by simp [rise0.1], by simp [rise0.2]⟩

theorem capacity {m q k : ℕ} (qk : q ≤ k)
    (partition : m ≤ q + (q+1)*(2^(k-q)-1)) :
    m+1 ≤ (q+1)*2^(k-q) ∧ (q+1)*2^(k-q) ≤ 2^k := by
  have pos : 1 ≤ 2^(k-q) := Nat.two_pow_pos _
  have small : q+1 ≤ 2^q := Nat.lt_two_pow_self
  constructor
  · have e : (q+1)*2^(k-q) = (q+1)*(2^(k-q)-1) + (q+1) := by
      rw [← Nat.mul_succ, Nat.succ_eq_add_one, Nat.sub_add_cancel pos]
    omega
  · simpa [← pow_add, Nat.add_sub_of_le qk] using Nat.mul_le_mul_right (2^(k-q)) small

#print axioms and_step
#print axioms or_step
#print axioms rise
#print axioms capacity

end Cross
