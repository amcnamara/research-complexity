import Lower

namespace FixedCap

open RoundedTest
open Finset

/-- A zero sum on any block and a period equal to its length. -/
def Flat (p : ℕ) (f : ℕ → F) : Prop :=
  (∀ x, ∑ i ∈ range (2^p), f (x+i) = 0) ∧ (∀ x, f (x+2^p) = f x)

lemma flat_zero (p : ℕ) : Flat p (fun _ => 0) := by simp [Flat]

lemma Flat.add {p : ℕ} {f g : ℕ → F} (a : Flat p f) (b : Flat p g) :
    Flat p (fun x => f x + g x) := by
  constructor
  · intro x
    rw [sum_add_distrib, a.1, b.1, zero_add]
  · intro x
    simp only [a.2, b.2]

lemma Flat.mul {p : ℕ} {f : ℕ → F} (a : Flat p f) (b : F) :
    Flat p (fun x => f x * b) := by
  constructor
  · intro x
    rw [← sum_mul, a.1, zero_mul]
  · intro x
    simp only [a.2]

theorem flat_column (p i : ℕ) (low : i+1 < 2^p) : Flat p (fun x => C x i) := by
  refine ⟨?_, fun x => unchanged p x i (by omega)⟩
  intro x
  induction p generalizing x i with
  | zero => rw [pow_zero] at low; omega
  | succ p ih =>
    rw [pow_succ, Nat.mul_two] at low ⊢
    rw [sum_range_add, add_comm, ← sum_add_distrib]
    simp only [show ∀ t, x+(2^p+t)=x+t+2^p from fun t => by omega, difference]
    by_cases e : 2^p ≤ i
    · simp only [e, if_true]
      exact ih _ (by omega) _
    · simp [e]

/-- Constant values on all but the last entry determine the last one. -/
theorem last {p : ℕ} {f : ℕ → F} (h : Flat p f) (hp : 2 ≤ 2^p)
    (x : ℕ) (a : F) (seen : ∀ i, i+1 < 2^p → f (x+i) = a) :
    f (x+(2^p-1)) = a := by
  have hc := (flat_column p 0 (by omega)).mul a
  have u := h.1 x
  have v := hc.1 x
  simp only [show ∀ z, C z 0 = 1 from fun z => by simp [C], one_mul] at v
  have e : ∑ i ∈ range (2^p-1), f (x+i) = ∑ _i ∈ range (2^p-1), a := by
    apply sum_congr rfl
    intro i hi
    exact seen i (by have := mem_range.mp hi; omega)
  have split : 2^p = 2^p-1+1 := by omega
  rw [split, sum_range_succ, e] at u
  rw [split, sum_range_succ] at v
  exact add_left_cancel (u.trans v.symm)

abbrev Function2 := ℕ → ℕ → F

def gap (q : ℕ) (P : Function2) (b w : ℕ) := P b (w+2*q) + P b w

def across (q : ℕ) (P : Function2) (b : ℕ) :=
  gap q P b (3*q-1) + gap q P b (3*q)

def along (q : ℕ) (P : Function2) (b : ℕ) :=
  gap q P (b+q) (3*q) + gap q P b (3*q)

def term (i l b w : ℕ) := C b i * C w l

lemma stepGap (p i l b w : ℕ) :
    gap (2^p) (term i l) b w =
    C b i * (if 2*2^p ≤ l then C w (l-2*2^p) else 0) := by
  unfold gap term
  rw [← mul_add, show 2*2^p = 2^(p+1) by rw [pow_succ, Nat.mul_comm], difference]

/-- The first difference costs 2q. Variation in the remaining winding
    requires a further h. A second count difference costs q. -/
theorem two_bounds {p t i l : ℕ} (scale : 2^t ∣ (2:ℕ)^p) (div : 2^t ∣ l)
    (cost : i+l+2 ≤ 3*2^p+2^t) :
    Flat p (across (2^p) (term i l)) ∧ Flat t (along (2^p) (term i l)) := by
  constructor
  · unfold across
    by_cases e : 2*2^p < l
    · have r := Nat.dvd_sub div (dvd_mul_of_dvd_right scale 2)
      have h := Nat.le_of_dvd (by omega : 0 < l - 2*2^p) r
      simp only [stepGap, ← mul_add]
      exact (flat_column p i (by omega)).mul _
    · rcases Nat.eq_or_lt_of_le (le_of_not_gt e) with a | a
      · subst l
        simp only [stepGap, le_refl, if_true, Nat.sub_self,
          show ∀ z, C z 0 = 1 from fun z => by simp [C], twice]
        exact flat_zero p
      · simp only [stepGap, if_neg (by omega : ¬ 2*2^p ≤ l), mul_zero, zero_add]
        exact flat_zero p
  · unfold along
    simp only [stepGap, ← add_mul, difference]
    by_cases a : 2*2^p ≤ l
    · by_cases b : 2^p ≤ i
      · simp only [b, if_true]
        exact (flat_column t (i-2^p) (by omega)).mul _
      · simp only [b, if_false, zero_mul]
        exact flat_zero t
    · simp only [a, if_false, mul_zero]
      exact flat_zero t

#print axioms flat_column
#print axioms last
#print axioms two_bounds

def poly : List (ℕ × ℕ) → Function2
  | [] => fun _ _ => 0
  | (i,l)::L => fun b w => term i l b w + poly L b w

theorem bounds {p t : ℕ} (scale : 2^t ∣ (2:ℕ)^p) (L : List (ℕ × ℕ))
    (cost : ∀ z ∈ L, 2^t ∣ z.2 ∧ z.1+z.2+2 ≤ 3*2^p+2^t) :
    Flat p (across (2^p) (poly L)) ∧ Flat t (along (2^p) (poly L)) := by
  induction L with
  | nil =>
    simp only [across, along, gap, poly, zero_add]
    exact ⟨flat_zero _,flat_zero _⟩
  | cons z L ih =>
    obtain ⟨i,l⟩ := z
    have h := cost (i,l) (List.mem_cons_self ..)
    obtain ⟨a,b⟩ := two_bounds (i := i) (l := l) scale h.1 h.2
    obtain ⟨c,d⟩ := ih (fun z hz => cost z (List.mem_cons_of_mem _ hz))
    have e (q x w : ℕ) : gap q (poly ((i,l)::L)) x w =
        gap q (term i l) x w + gap q (poly L) x w := by
      simp only [gap,poly]
      ac_rfl
    constructor
    · have u : across (2^p) (poly ((i,l)::L)) =
          fun x => across (2^p) (term i l) x + across (2^p) (poly L) x := by
        funext x
        simp only [across,e]
        ac_rfl
      rw [u]
      exact a.add c
    · have u : along (2^p) (poly ((i,l)::L)) =
          fun x => along (2^p) (term i l) x + along (2^p) (poly L) x := by
        funext x
        simp only [along,e]
        ac_rfl
      rw [u]
      exact b.add d

/-- The three intervals of pair sums prescribed by the margin. -/
def Required (q h : ℕ) (P : Function2) :=
  (∀ b, q-1 ≤ b → b ≤ 2*q-2 → gap q P b (3*q-1) = 1) ∧
  (∀ b, q ≤ b → b ≤ 2*q-1 → gap q P b (3*q) = 1) ∧
  (∀ b, b+2 ≤ h → gap q P b (3*q) = 0)

lemma repeated {t : ℕ} {f : ℕ → F} (flat : Flat t f) (k x : ℕ) :
    f (x+2^t*k) = f x := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Nat.mul_succ, ← Nat.add_assoc, flat.2, ih]

theorem lower {p t : ℕ} (scale : 2^t ∣ (2:ℕ)^p) (small : 2^t < (2:ℕ)^p)
    (pos : 2 ≤ (2:ℕ)^t) (L : List (ℕ × ℕ))
    (cost : ∀ z ∈ L, 2^t ∣ z.2 ∧ z.1+z.2+2 ≤ 3*2^p+2^t) :
    ¬Required (2^p) (2^t) (poly L) := by
  rintro ⟨one,two,zero⟩
  obtain ⟨u,v⟩ := bounds scale L cost
  have e := last u (by omega) (2^p) 0 (by
    intro i hi
    unfold across
    rw [one _ (by omega) (by omega), two _ (by omega) (by omega), twice])
  rw [Nat.add_comm, u.2] at e
  unfold across at e
  rw [one _ (by omega) (by omega)] at e
  have y := last v pos 0 1 (by
    intro i hi
    unfold along
    rw [two _ (by omega) (by omega), zero _ (by omega), add_zero])
  rw [Nat.zero_add] at y
  have h : 2^t ∣ (2^p-2^t:ℕ) := Nat.dvd_sub scale (dvd_refl _)
  obtain ⟨k,hk⟩ := h
  rw [← repeated v k, ← hk, show 2^t-1+(2^p-2^t)=2^p-1 by omega] at y
  unfold along at y
  rw [two _ (by omega) (by omega), e] at y
  exact zero_ne_one y

#print axioms bounds
#print axioms lower
end FixedCap
