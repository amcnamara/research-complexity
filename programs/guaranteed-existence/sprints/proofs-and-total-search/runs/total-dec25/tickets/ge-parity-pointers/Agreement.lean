import Pointers

/-! A deterministic pointer transcript is stable when its input residual
and all the rows it queried are unchanged. The row set can depend on the input. -/
namespace Agreement
open Residual Pointers Finset
open scoped Classical
noncomputable section
variable {V : Type} {t : ℕ}

abbrev Pointer (V : Type) (t : ℕ) := V → Input t → Option V
abbrev Log (V : Type) (t : ℕ) := V → Input t → Finset (Fin t)

def Budget (tag : V → Tag t) (q : ℕ) (p : Pointer V t) (R : Log V t) : Prop :=
  ∀ v x, (R v x).card ≤ q ∧ ∀ y, readAt x (tag v) = readAt y (tag v) →
    (∀ i ∈ R v x, x.2 i = y.2 i) → R v y = R v x ∧ p v y = p v x

variable (s p : Pointer V t) (R T : Log V t)

def edge (x : Input t) (u v : V) : ℤ :=
  if s u x = some v ∧ p v x = some u then 1 else 0

def incidence (x : Input t) (v u : V) (b : Bool) : ℤ :=
  if b then edge s p x u v else -edge s p x v u

def seen (x : Input t) (v u : V) (b : Bool) :=
  if b then R u x ∪ T v x else R v x ∪ T u x

variable (tag : V → Tag t) (root : V)

def mask (x : Input t) (v : V) : ℤ :=
  if v ≠ root ∧ Valid x (tag v) then 1 else 0

def term (v u : V) (b : Bool) (S : Finset (Fin t)) (x : Input t) : ℤ :=
  if seen R T x v u b = S then mask tag root x v * incidence s p x v u b else 0

theorem stable {q : ℕ} (hs : Budget tag q s R) (hp : Budget tag q p T)
    (v u : V) (b : Bool) (x y : Input t)
    (hv : readAt x (tag v) = readAt y (tag v))
    (hu : readAt x (tag u) = readAt y (tag u))
    (hr : ∀ i ∈ seen R T x v u b, x.2 i = y.2 i) :
    seen R T y v u b = seen R T x v u b ∧
      incidence s p y v u b = incidence s p x v u b := by
  cases b
  · simp only [seen, Bool.false_eq_true, if_false] at hr
    obtain ⟨a,c⟩ := (hs v x).2 y hv (fun i hi => hr i (mem_union_left _ hi))
    obtain ⟨d,e⟩ := (hp u x).2 y hu (fun i hi => hr i (mem_union_right _ hi))
    simp [seen, incidence, edge, a, c, d, e]
  · simp only [seen, if_true] at hr
    obtain ⟨a,c⟩ := (hs u x).2 y hu (fun i hi => hr i (mem_union_left _ hi))
    obtain ⟨d,e⟩ := (hp v x).2 y hv (fun i hi => hr i (mem_union_right _ hi))
    simp [seen, incidence, edge, a, c, d, e]

theorem reads_term {q : ℕ} (hs : Budget tag q s R) (hp : Budget tag q p T)
    (v u : V) (b : Bool) (S : Finset (Fin t)) :
    Reads (tag v) (tag u) S (term s p R T tag root v u b S) := by
  intro x y hv hu hr
  by_cases hx : seen R T x v u b = S
  · obtain ⟨h,a⟩ := stable s p R T tag hs hp v u b x y hv hu (hx.symm ▸ hr)
    simp [term, h, a, hx, mask, Valid, hv]
  · have hy : seen R T y v u b ≠ S := by
      intro h
      have he := stable s p R T tag hs hp v u b y x hv.symm hu.symm
        (fun i hi => (hr i (h ▸ hi)).symm)
      exact hx (he.1.trans h)
    simp [term,hx,hy]

variable [Fintype V]

def flow (x : Input t) (v : V) := ∑ u, ∑ b : Bool, incidence s p x v u b

theorem balance (x : Input t) (hroot : flow s p x root = -1)
    (decode : ∀ v, v ≠ root → flow s p x v ≠ 0 → Valid x (tag v)) :
    ∑ v, mask tag root x v * flow s p x v = 1 := by
  have hz : ∑ v, flow s p x v = 0 := by
    simp only [flow, Fintype.sum_bool, incidence, if_true, Bool.false_eq_true, if_false,
      ← sub_eq_add_neg, sum_sub_distrib]
    rw [sum_comm, sub_self]
  have point (v : V) : mask tag root x v * flow s p x v =
      flow s p x v + if v = root then 1 else 0 := by
    by_cases e : v = root
    · subst v; simp [mask, hroot]
    by_cases h : flow s p x v = 0
    · simp [h,e]
    simp [mask,e,decode v e h]
  simp_rw [point]
  rw [sum_add_distrib,hz]
  simp


theorem lower_bound {q : ℕ} (hs : Budget tag q s R) (hp : Budget tag q p T)
    (hroot : ∀ x, flow s p x root = -1)
    (decode : ∀ x v, v ≠ root → flow s p x v ≠ 0 → Valid x (tag v)) :
    t ≤ 4*q+5 := by
  have bound (x : Input t) (v u : V) (b : Bool) : (seen R T x v u b).card ≤ 2*q := by
    rw [two_mul]
    cases b
    · exact (card_union_le _ _).trans (Nat.add_le_add (hs v x).1 (hp u x).1)
    · exact (card_union_le _ _).trans (Nat.add_le_add (hs u x).1 (hp v x).1)
  let cap (S : Finset (Fin t)) := if S.card ≤ 2*q then S else ∅
  refine pointer_bound (L := V × V × Bool × Finset (Fin t)) q
    (fun l => tag l.1) (fun l => tag l.2.1) (fun l => cap l.2.2.2)
    (fun l => term s p R T tag root l.1 l.2.1 l.2.2.1 l.2.2.2) ?_ ?_ ?_ ?_
  · rintro ⟨v,u,b,S⟩
    change (cap S).card ≤ 2*q
    unfold cap
    split <;> simp_all only [card_empty, Nat.zero_le]
  · rintro ⟨v,u,b,S⟩
    by_cases h : S.card ≤ 2*q
    · simpa only [cap, if_pos h] using reads_term s p R T tag root hs hp v u b S
    intro x y _ _ _
    have he (x : Input t) : seen R T x v u b ≠ S :=
      fun e => h (e ▸ bound x v u b)
    simp only [term, if_neg (he x), if_neg (he y)]
  · rintro ⟨v,u,b,S⟩ x hn
    by_contra notValid
    apply hn
    simp [term, mask, notValid]
  · intro x
    simp only [Fintype.sum_prod_type]
    have each (v u : V) (b : Bool) : (∑ S, term s p R T tag root v u b S x) =
        mask tag root x v * incidence s p x v u b := by simp [term]
    simp_rw [each, ← mul_sum]
    exact balance s p tag root x (hroot x) (decode x)

#print axioms Agreement.lower_bound
end
end Agreement
