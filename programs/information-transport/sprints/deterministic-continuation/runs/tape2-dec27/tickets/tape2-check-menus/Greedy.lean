import Mathlib.Combinatorics.Pigeonhole
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Powerset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/- An independent menu argument. Count patterns by agreements with a
baseline, so each residual pattern is a subset of the residual index set. -/
namespace MenuCheck
open Finset
variable {I X : Type}

/-- If every residual pattern agrees on nine tenths, there are at most
the square root of the ambient number of patterns. -/
theorem sparse (R : Finset I) (D : Finset (Finset I))
    (sub : D ⊆ R.powerset) (h : ∀ d ∈ D, 9 * #R ≤ 10 * #d) :
    (#D)^2 ≤ 2^#R := by
  let a := (9 * #R + 9) / 10
  have H : #D * 8^a ≤ 9^#R := by
    calc
      _ = ∑ _d ∈ D, 8^a := by rw [sum_const, nsmul_eq_mul, Nat.cast_id]
      _ ≤ ∑ d ∈ D, 8^#d := by
        apply sum_le_sum
        intro d hd
        apply Nat.pow_le_pow_right (by decide)
        have := h d hd
        unfold a
        omega
      _ ≤ ∑ d ∈ R.powerset, 8^#d := sum_le_sum_of_subset sub
      _ = 9^#R := by
        simpa only [prod_const] using (prod_add_one (f := fun _ : I => (8:ℕ)) R).symm
  apply (Nat.pow_le_pow_iff_left (n := 5) (by decide)).mp
  apply Nat.le_of_mul_le_mul_right (c := (8^9)^#R) _ (Nat.pow_pos (by decide))
  calc
    _ = (#D)^10 * 8^(9 * #R) := by rw [← Nat.pow_mul, ← Nat.pow_mul]
    _ ≤ (#D)^10 * 8^(a * 10) := by
      apply Nat.mul_le_mul_left
      apply Nat.pow_le_pow_right (by decide)
      unfold a
      omega
    _ = (#D * 8^a)^10 := by rw [Nat.mul_pow, Nat.pow_mul]
    _ ≤ (9^#R)^10 := Nat.pow_le_pow_left H _
    _ = (9^10)^#R := by rw [← Nat.pow_mul, Nat.mul_comm, Nat.pow_mul]
    _ ≤ (2^5 * 8^9)^#R := Nat.pow_le_pow_left (by decide) _
    _ = _ := by rw [Nat.mul_pow, ← Nat.pow_mul, Nat.mul_comm 5, Nat.pow_mul]

variable [DecidableEq I]

def agree (bit : X → I → Bool) (b : X) (R : Finset I) (x : X) :=
  R.filter fun i => bit b i = bit x i

/-- At most one extra menu query per round. Any coordinate no longer
remaining has a witness differing from the baseline. -/
theorem reduce [DecidableEq X] (bit : X → I → Bool) (b : X) (S : Finset I) (m : ℕ) :
    ∃ (A : Finset X) (R : Finset I), #A ≤ m ∧
      (∀ i ∈ S, i ∉ R → ∃ x ∈ A, bit b i ≠ bit x i) ∧
      ((∀ y, 9 * #R ≤ 10 * #(agree bit b R y)) ∨ 10^m * #R ≤ 9^m * #S) := by
  classical
  induction m generalizing S with
  | zero => exact ⟨∅, S, by simp, by simp, Or.inr (by simp)⟩
  | succ m ih =>
    by_cases h : ∀ y, 9 * #S ≤ 10 * #(agree bit b S y)
    · exact ⟨∅, S, by simp, by simp, Or.inl h⟩
    push_neg at h
    obtain ⟨y, hy⟩ := h
    obtain ⟨A, R, ha, cover, stop⟩ := ih (agree bit b S y)
    refine ⟨insert y A, R, le_trans (card_insert_le _ _) (Nat.add_le_add_right ha 1), ?_, ?_⟩
    · intro i hi hiR
      by_cases e : bit b i = bit y i
      · obtain ⟨x, hx, hne⟩ := cover i (mem_filter.mpr ⟨hi, e⟩) hiR
        exact ⟨x, mem_insert_of_mem hx, hne⟩
      · exact ⟨y, mem_insert_self _ _, e⟩
    · refine stop.imp_right fun hs => ?_
      calc
        _ = 10 * (10^m * #R) := by rw [pow_succ', Nat.mul_assoc]
        _ ≤ 10 * (9^m * #(agree bit b S y)) := Nat.mul_le_mul_left _ hs
        _ = 9^m * (10 * #(agree bit b S y)) := Nat.mul_left_comm _ _ _
        _ ≤ 9^m * (9 * #S) := Nat.mul_le_mul_left _ hy.le
        _ = _ := by rw [pow_succ, Nat.mul_assoc]

variable [Fintype I] [Fintype X]

def patterns (bit : X → I → Bool) (b : X) (R : Finset I) :=
  univ.image (agree bit b R)

omit [DecidableEq I] [Fintype I] [Fintype X] in
theorem read_pattern (bit : X → I → Bool) (b : X) (x y : X) (S : Finset I)
    (h : agree bit b S x = agree bit b S y) (i : I) (hi : i ∈ S) : bit x i = bit y i := by
  have u : i ∈ agree bit b S x ↔ i ∈ agree bit b S y := h ▸ Iff.rfl
  simp only [agree, mem_filter, hi, true_and] at u
  cases hb : bit b i <;> cases hx : bit x i <;> cases hy : bit y i <;> simp_all

theorem split_bound (bit : X → I → Bool) (inj : Function.Injective bit) (b : X)
    (R : Finset I) :
    Fintype.card X ≤ #(patterns bit b R) * 2^(Fintype.card I - #R) := by
  let f (x : X) := (agree bit b R x, agree bit b Rᶜ x)
  have g : Function.Injective f := by
    intro x y h
    apply inj
    funext i
    by_cases hi : i ∈ R
    · exact read_pattern bit b x y R (congrArg Prod.fst h) i hi
    · exact read_pattern bit b x y Rᶜ (congrArg Prod.snd h) i (mem_compl.mpr hi)
  have a : ∀ x ∈ univ, f x ∈ patterns bit b R ×ˢ (Rᶜ).powerset := by
    intro x hx
    exact mem_product.mpr ⟨mem_image_of_mem _ hx, mem_powerset.mpr (filter_subset _ _)⟩
  simpa only [card_univ, card_product, card_powerset, card_compl] using
    card_le_card_of_injOn f a g.injOn

theorem greedy [DecidableEq X] (bit : X → I → Bool) (inj : Function.Injective bit)
    (b : X) (Z : ℕ) (len : Fintype.card I ≤ 33 * Z)
    (dense : (2^Fintype.card I)^16 ≤ Fintype.card X ^ 16 * 2^Z) :
    ∃ (A : Finset X) (R : Finset I), #A ≤ 61 ∧ b ∈ A ∧
      (∀ i ∉ R, ∃ x ∈ A, bit b i ≠ bit x i) ∧ #(patterns bit b R)^16 ≤ 2^Z := by
  obtain ⟨A, R, ha, cover, stop⟩ := reduce bit b univ 60
  refine ⟨insert b A, R, le_trans (card_insert_le _ _) (Nat.add_le_add_right ha 1),
    mem_insert_self _ _, ?_, ?_⟩
  · intro i hi
    obtain ⟨x, hx, hne⟩ := cover i (mem_univ _) hi
    exact ⟨x, mem_insert_of_mem hx, hne⟩
  let D := patterns bit b R
  have sub : D ⊆ R.powerset := by
    intro d hd
    obtain ⟨x, _, rfl⟩ := mem_image.mp hd
    exact mem_powerset.mpr (filter_subset _ _)
  change (#D)^16 ≤ 2^Z
  rcases stop with hs | hs
  · have sq : (#D)^2 ≤ 2^#R := by
      apply sparse R D sub
      intro d hd
      obtain ⟨x, _, rfl⟩ := mem_image.mp hd
      exact hs x
    let E := 2^(Fintype.card I - #R)
    have h : Fintype.card X * #D ≤ 2^Fintype.card I := by
      calc
        _ ≤ #D * E * #D := Nat.mul_le_mul_right _ (split_bound bit inj b R)
        _ = E * (#D)^2 := by rw [Nat.mul_comm (#D) E, Nat.mul_assoc, Nat.pow_two]
        _ ≤ E * 2^#R := Nat.mul_le_mul_left _ sq
        _ = _ := by unfold E; rw [← Nat.pow_add, Nat.sub_add_cancel (card_le_univ R)]
    have p : Fintype.card X > 0 := Fintype.card_pos_iff.mpr ⟨b⟩
    apply Nat.le_of_mul_le_mul_left _ (Nat.pow_pos (n := 16) p)
    rw [← Nat.mul_pow]
    exact le_trans (Nat.pow_le_pow_left h 16) dense
  · rw [card_univ] at hs
    have small : #R * 16 ≤ Z := by omega
    have a : #D ≤ 2^#R := (card_powerset R) ▸ card_le_card sub
    refine le_trans (Nat.pow_le_pow_left a 16) ?_
    rw [← Nat.pow_mul]
    exact Nat.pow_le_pow_right (by decide) small

/- Extract a large class without any rounding of the cardinality bound. -/
omit [DecidableEq I] [Fintype I] in
theorem fiber {Y : Type} [Fintype Y] (f : X → Y) (b : X) :
    ∃ G : Finset X, Fintype.card X ≤ #G * Fintype.card Y ∧
      ∀ x ∈ G, ∀ z ∈ G, f x = f z := by
  classical
  have p : 0 < Fintype.card X := Fintype.card_pos_iff.mpr ⟨b⟩
  have q : 0 < Fintype.card Y := Fintype.card_pos_iff.mpr ⟨f b⟩
  obtain ⟨y, hy⟩ := Fintype.exists_lt_card_fiber_of_mul_lt_card f
    (lt_of_le_of_lt (Nat.mul_div_le (Fintype.card X - 1) (Fintype.card Y)) (by omega))
  refine ⟨univ.filter fun x => f x = y, ?_, ?_⟩
  · have := (Nat.div_lt_iff_lt_mul q).mp hy
    omega
  · intro x hx z hz
    exact (mem_filter.mp hx).2.trans (mem_filter.mp hz).2.symm

/-- An actual menu entry is an entire array on J. Each site can read any
one logical coordinate or a constant. Repetition is allowed.
Across the class G all target codes agree on every donor's displayed values. -/
theorem menus [DecidableEq X] {J K Γ : Type} [Fintype K]
    (bit : X → I → Bool) (inj : Function.Injective bit)
    (b : X) (Z : ℕ) (len : Fintype.card I ≤ 33 * Z)
    (dense : (2^Fintype.card I)^16 ≤ Fintype.card X ^ 16 * 2^Z)
    (read : X → J → Bool)
    (site : ∀ j, (∀ y, read y j = read b j) ∨ (∃ i, ∀ y, read y j = bit y i))
    (code : X → J → Bool → Γ) (menu : X → K → J → Γ)
    (available : ∀ x y, ∃ k, ∀ j, menu y k j = code x j (read y j)) :
    ∃ (G : Finset X) (p : ℕ), p^16 ≤ 2^Z ∧
      Fintype.card X ≤ #G * (p * Fintype.card K ^ 62) ∧
      ∀ x ∈ G, ∀ z ∈ G, ∀ j, code x j (read z j) = code z j (read z j) := by
  classical
  obtain ⟨A, R, ha, hb, cover, cost⟩ := greedy bit inj b Z len dense
  let D := patterns bit b R
  let label : X → D := fun x => ⟨agree bit b R x, mem_image_of_mem _ (mem_univ x)⟩
  have reps : ∀ d : D, ∃ y : X, agree bit b R y = d.val := by
    intro d
    obtain ⟨y, _, hy⟩ := mem_image.mp d.property
    exact ⟨y, hy⟩
  choose rep rep_ok using reps
  choose idx ok using available
  let key (x : X) : D × (↥A → K) × K :=
    (label x, fun y => idx x y.val, idx x (rep (label x)))
  obtain ⟨G, size, same⟩ := fiber key b
  refine ⟨G, #D, cost, ?_, ?_⟩
  · simp only [Fintype.card_prod, Fintype.card_fun, Fintype.card_coe] at size
    apply le_trans size
    apply Nat.mul_le_mul_left
    apply Nat.mul_le_mul_left
    rw [← pow_succ]
    apply Nat.pow_le_pow_right (Fintype.card_pos_iff.mpr ⟨idx b b⟩)
    omega
  · intro x hx z hz j
    have eq := same x hx z hz
    have pair : (fun y : ↥A => idx x y.val) = (fun y : ↥A => idx z y.val) :=
      congrArg (fun t => t.2.1) eq
    suffices h : ∃ y, read y j = read z j ∧ idx x y = idx z y by
      obtain ⟨y, hy, he⟩ := h
      rw [← hy, ← ok x y j, ← ok z y j, he]
    rcases site j with c | ⟨i, c⟩
    · exact ⟨b, (c z).symm, congrFun pair ⟨b, hb⟩⟩
    simp only [c]
    by_cases hi : i ∈ R
    · have el : label x = label z := congrArg Prod.fst eq
      have last : idx x (rep (label x)) = idx z (rep (label z)) :=
        congrArg (fun t => t.2.2) eq
      rw [el] at last
      exact ⟨rep (label z), read_pattern bit b _ z R (rep_ok (label z)) _ hi, last⟩
    by_cases e : bit b i = bit z i
    · exact ⟨b, e, congrFun pair ⟨b, hb⟩⟩
    obtain ⟨y, hy, diff⟩ := cover _ hi
    refine ⟨y, ?_, congrFun pair ⟨y, hy⟩⟩
    revert e diff
    cases bit b i <;> cases bit y i <;> cases bit z i <;> decide

#print axioms sparse
#print axioms reduce
#print axioms split_bound
#print axioms greedy
#print axioms fiber
#print axioms menus

end MenuCheck
