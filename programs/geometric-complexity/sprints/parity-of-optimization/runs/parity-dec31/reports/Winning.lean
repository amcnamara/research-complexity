import OrderedMenus

/- Positive support sets can vary on a component.  The cover
   hypothesis bounds the number of sets needed after fixing the
   common bits.  The domain of a partial assignment is free. -/
namespace Winning
open Finset OrderedMenus PortBuckets
variable {g k K d : ℕ}

abbrev Bits (g : ℕ) := Fin g → Bool

def extensions (L : Finset (Fin g)) (b : Bits g) : Finset (Bits g) :=
  Fintype.piFinset fun i => if i ∈ L then {b i} else univ

theorem fits (L : Finset (Fin g)) (b z : Bits g) :
    z ∈ extensions L b ↔ ∀ i ∈ L, z i = b i := by
  rw [extensions, Fintype.mem_piFinset]
  constructor
  · intro h i hi
    simpa [hi] using h i
  · intro h i
    by_cases hi : i ∈ L
    · simp [hi, h i hi]
    · simp [hi]

theorem frequency (L : Finset (Fin g)) (b : Bits g) :
    2^L.card * (extensions L b).card = 2^g := by
  rw [extensions, Fintype.card_piFinset]
  have h : (2:ℕ)^L.card = ∏ i : Fin g, if i ∈ L then (2:ℕ) else 1 := by
    rw [← prod_filter]
    simp
  rw [h, ← prod_mul_distrib]
  calc
    _ = ∏ _i : Fin g, (2:ℕ) := by
      apply prod_congr rfl
      intro i _
      by_cases hi : i ∈ L <;> simp [hi]
    _ = _ := by simp

/-- Among the next blocks retained for one choice of bits, each
    selected slot has a common set of payloads wherever it is used. -/
theorem shared (F : Finset (Block k)) (sel : Block k → Fin K → Prop)
    (p : Block k → Fin K → Block k → Prop)
    (test : ∀ a b, b ∈ F → ((a ∩ b).card ≠ 1 ↔ ∃ i, sel b i ∧ p b i a))
    (coh : ∀ b ∈ F, ∀ c ∈ F, ∀ i, sel b i → sel c i → ∀ a, p b i a ↔ p c i a) :
    HasCover F K := by
  refine ⟨fun i a => ∃ c ∈ F, sel c i ∧ p c i a, fun i b => sel b i, ?_⟩
  intro a b hb
  rw [test a b hb]
  constructor
  · rintro ⟨i,h,ha⟩
    exact ⟨i, ⟨b,hb,h,ha⟩,h⟩
  · rintro ⟨i, ⟨c,hc,u,v⟩,h⟩
    exact ⟨i,h,(coh c hc b hb i u h a).mp v⟩

theorem count {q : ℕ} (F : Finset (Block k)) (E : Block k → Finset (Bits g))
    (size : ∀ z : Bits g, (F.filter fun a => z ∈ E a).card ≤ q) :
    (∑ a ∈ F, (E a).card) ≤ 2^g * q := by
  classical
  calc
    _ = ∑ a ∈ F, ∑ z : Bits g, if z ∈ E a then 1 else 0 := by
      apply sum_congr rfl
      intro a _
      rw [← card_filter]
      simp
    _ = ∑ z : Bits g, (F.filter fun a => z ∈ E a).card := by
      rw [sum_comm]
      simp only [card_filter]
    _ ≤ ∑ _z : Bits g, q := sum_le_sum fun z _ => size z
    _ = _ := by simp [Bits, Fintype.card_fun]

theorem mass (F : Finset (Block k)) (E : Block k → Finset (Bits g))
    (covers : ∀ z : Bits g, HasCover (F.filter fun a => z ∈ E a) K) :
    (∑ a ∈ F, (E a).card) ≤ 2^g * cap k K :=
  count F E fun z => branch (covers z)

theorem single (F : Finset (Block k)) (E : Block k → Finset (Bits g))
    (label : Block k → Fin K)
    (distinguish : ∀ a ∈ F, ∀ b ∈ F, ∀ z, z ∈ E a → z ∈ E b → label a = label b → a = b) :
    (∑ a ∈ F, (E a).card) ≤ 2^g * K := by
  apply count
  intro z
  have hinj : Set.InjOn label ↑(F.filter fun a => z ∈ E a) := by
    intro a ha b hb eq
    obtain ⟨af,az⟩ := mem_filter.mp ha
    obtain ⟨bf,bz⟩ := mem_filter.mp hb
    exact distinguish a af b bf z az bz eq
  rw [← card_image_of_injOn hinj]
  simpa using card_le_univ ((F.filter fun a => z ∈ E a).image label)

theorem sparse (F : Finset (Block k)) (L : Block k → Finset (Fin g))
    (b : Block k → Bits g) (few : ∀ a ∈ F, (L a).card ≤ d)
    (covers : ∀ z : Bits g, HasCover (F.filter fun a => z ∈ extensions (L a) (b a)) K) :
    F.card ≤ 2^d * cap k K := by
  apply Nat.le_of_mul_le_mul_left (c := 2^g) _ (by positivity)
  calc
    _ = ∑ _a ∈ F, 2^g := by simp [mul_comm]
    _ ≤ ∑ a ∈ F, 2^d * (extensions (L a) (b a)).card := by
      apply sum_le_sum
      intro a ha
      rw [← frequency (L a) (b a)]
      exact Nat.mul_le_mul_right _ (Nat.pow_le_pow_right (by decide) (few a ha))
    _ ≤ 2^d * (2^g * cap k K) := by
      rw [← mul_sum]
      exact Nat.mul_le_mul_left _ (mass F (fun a => extensions (L a) (b a)) covers)
    _ = _ := by ring

/-- The winner need only dominate from below on the segment.
    The other input is bounded above by convexity. -/
theorem strict (p q u v a b t : ℝ) (left : u < p) (right : v < q)
    (lo : 0 ≤ t) (hi : t ≤ 1)
    (win : (1-t)*p+t*q ≤ a) (lose : b ≤ (1-t)*u+t*v) : b < a := by
  have h : (1-t)*u+t*v < (1-t)*p+t*q := by
    rcases eq_or_lt_of_le lo with ht|ht
    · subst t
      simpa
    · have w := mul_le_mul_of_nonneg_left left.le (sub_nonneg.mpr hi)
      exact add_lt_add_of_le_of_lt w (mul_lt_mul_of_pos_left right ht)
  exact lt_of_le_of_lt lose (lt_of_lt_of_le h win)

/-- On the selected approaches there are three separate bands. -/
def mark (z y : ℝ) := min z (min |2*z-4*y| |2*y-4*z|)

theorem band (z y : ℝ) (h : 4*y ≤ z ∨ (3*z ≤ 4*y ∧ 2*y ≤ 3*z) ∨ 5*z ≤ 2*y)
    (hz : 0 ≤ z) : mark z y = z := by
  apply min_eq_left
  apply le_min
  · rw [le_abs]
    rcases h with h|h|h
    · left; linarith
    · right; linarith
    · right; linarith
  · rw [le_abs]
    rcases h with h|h|h
    · right; linarith
    · right; linarith
    · left; linarith

theorem cut (z y : ℝ) (hz : 0 ≤ z) (h : 2*y = z ∨ y = 2*z) : mark z y = 0 := by
  rcases h with h|h
  · have t : 2*z-4*y = 0 := by linarith
    simp [mark, t, min_eq_left (abs_nonneg (2*y-4*z)), min_eq_right hz]
  · have t : 2*y-4*z = 0 := by linarith
    simp [mark, t, min_eq_right (abs_nonneg (2*z-4*y)), min_eq_right hz]

#print axioms fits
#print axioms frequency
#print axioms shared
#print axioms count
#print axioms mass
#print axioms single
#print axioms sparse
#print axioms strict
#print axioms band
#print axioms cut
end Winning
