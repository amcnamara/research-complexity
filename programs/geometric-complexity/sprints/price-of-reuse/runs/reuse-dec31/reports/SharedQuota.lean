import Mathlib.Tactic.Linarith
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.Module.BigOperators
import Mathlib.Algebra.Module.Pi
import Mathlib.Tactic.Ring
import Mathlib.Data.Nat.ModEq
import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.Algebra.Module.Submodule.Range
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Module.Submodule.LinearMap
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.BigOperators.GroupWithZero.Finset

/- Verification of the count in the earlier-rows report, equation (2).
All pairs are incidences. Their weights are not additional copies. -/
namespace SharedQuota
open Finset

abbrev Edge := ℕ × ℕ

def Fits (m w q B : ℕ) (E : Finset Edge) : Prop :=
  (∀ e ∈ E, e.1 < m ∧ e.2 < w) ∧
  (∀ j, (E.filter (fun e => e.1 = j)).card ≤ q) ∧
  (∀ g, (E.filter (fun e => e.2 = g)).card ≤ B)

theorem countBy (E : Finset Edge) (f : Edge → ℕ) (n L : ℕ)
    (within : ∀ e ∈ E, f e < n)
    (load : ∀ j, (E.filter (fun e => f e = j)).card ≤ L) :
    E.card ≤ n * L := by
  have eq : E.filter (fun e => f e ∈ range n) = E :=
    filter_true_of_mem (fun e he => mem_range.mpr (within e he))
  have h := sum_le_sum (s := range n) (fun j _ => load j)
  rw [sum_card_fiberwise_eq_card_filter, eq, sum_const, card_range, smul_eq_mul] at h
  exact h

theorem bound {m w q B : ℕ} {E : Finset Edge} (h : Fits m w q B E) :
    E.card ≤ min (m*q) (w*B) :=
  le_min (countBy E Prod.fst m q (fun e he => (h.1 e he).1) h.2.1)
    (countBy E Prod.snd w B (fun e he => (h.1 e he).2) h.2.2)

def pair (q w n : ℕ) : Edge := (n / q, n % w)

/-- A run of q consecutive places in one source uses distinct recipients. -/
theorem pairInjective {w q : ℕ} (hq : 0 < q) (hw : q ≤ w) :
    Function.Injective (pair q w) := by
  intro x y eq
  have row : x / q = y / q := congrArg Prod.fst eq
  have col : Nat.ModEq w x y := congrArg Prod.snd eq
  have same : Nat.ModEq w (x % q) (y % q) := by
    apply Nat.ModEq.add_left_cancel' (q * (x / q))
    conv_rhs => rw [row]
    rw [Nat.div_add_mod, Nat.div_add_mod]
    exact col
  have rem := same.eq_of_lt_of_lt (lt_of_lt_of_le (Nat.mod_lt x hq) hw)
    (lt_of_lt_of_le (Nat.mod_lt y hq) hw)
  calc
    x = q * (x / q) + x % q := (Nat.div_add_mod x q).symm
    _ = y := by rw [row, rem, Nat.div_add_mod]

/-- Bound the size of a fiber by the number of possible distinct remainders. -/
theorem rowCount (N q : ℕ) (hq : 0 < q) (j : ℕ) :
    ((range N).filter (fun x => x / q = j)).card ≤ q := by
  have h (x : ℕ) (_ : x ∈ (range N).filter (fun n => n / q = j)) :
      x % q ∈ range q := mem_range.mpr (Nat.mod_lt x hq)
  suffices ((range N).filter (fun x => x / q = j)).card ≤ (range q).card by
    simpa only [card_range] using this
  apply card_le_card_of_injOn (fun x => x % q) h
  intro x hx y hy eq
  have same : x / q = y / q := (mem_filter.mp hx).2.trans (mem_filter.mp hy).2.symm
  change x % q = y % q at eq
  calc
    x = q * (x / q) + x % q := (Nat.div_add_mod x q).symm
    _ = y := by rw [same, eq, Nat.div_add_mod]

/-- Bound the use of one recipient by the number of distinct quotients. -/
theorem colCount (N w B : ℕ) (hw : 0 < w) (size : N ≤ w * B) (g : ℕ) :
    ((range N).filter (fun x => x % w = g)).card ≤ B := by
  have h (x : ℕ) (hx : x ∈ (range N).filter (fun n => n % w = g)) :
      x / w ∈ range B := by
    apply mem_range.mpr
    apply (Nat.div_lt_iff_lt_mul hw).mpr
    rw [Nat.mul_comm]
    exact lt_of_lt_of_le (mem_range.mp (mem_filter.mp hx).1) size
  suffices ((range N).filter (fun x => x % w = g)).card ≤ (range B).card by
    simpa only [card_range] using this
  apply card_le_card_of_injOn (fun x => x / w) h
  intro x hx y hy eq
  have same : x % w = y % w := (mem_filter.mp hx).2.trans (mem_filter.mp hy).2.symm
  change x / w = y / w at eq
  calc
    x = w * (x / w) + x % w := (Nat.div_add_mod x w).symm
    _ = y := by rw [same, eq, Nat.div_add_mod]

theorem attain (m w q B : ℕ) (hq : 0 < q) (hw : q ≤ w) :
    ∃ E : Finset Edge, Fits m w q B E ∧ E.card = min (m*q) (w*B) := by
  let N := min (m*q) (w*B)
  refine ⟨(range N).image (pair q w), ?_, ?_⟩
  · refine ⟨?_, ?_, ?_⟩
    · intro e he
      obtain ⟨x,hx,rfl⟩ := mem_image.mp he
      exact ⟨(Nat.div_lt_iff_lt_mul hq).mpr
        (lt_of_lt_of_le (mem_range.mp hx) (min_le_left _ _)),
        Nat.mod_lt x (lt_of_lt_of_le hq hw)⟩
    · intro j
      rw [filter_image]
      exact card_image_le.trans (rowCount N q hq j)
    · intro g
      rw [filter_image]
      exact card_image_le.trans
        (colCount N w B (lt_of_lt_of_le hq hw) (min_le_right _ _) g)
  · rw [card_image_of_injective _ (pairInjective hq hw), card_range]


/-- Stages use disjoint recipient labels. An edge is indexed by stage
and by a pair of indices local to that stage. -/
theorem exactTotal (t m k B : ℕ) (hk : 0 < k) :
    (∀ E : Fin t → Finset Edge, (∀ h, Fits m (m+k) k B (E h)) →
      ∑ h, (E h).card ≤ t * min (m*k) ((m+k)*B)) ∧
    (∃ E : Fin t → Finset Edge, (∀ h, Fits m (m+k) k B (E h)) ∧
      ∑ h, (E h).card = t * min (m*k) ((m+k)*B)) := by
  constructor
  · intro E hE
    have h := sum_le_sum (s := (univ : Finset (Fin t))) (fun i _ => bound (hE i))
    simpa only [sum_const, card_univ, Fintype.card_fin, smul_eq_mul] using h
  · obtain ⟨E,hE,eq⟩ := attain m (m+k) k B hk (Nat.le_add_left k m)
    refine ⟨fun _ => E, fun _ => hE, ?_⟩
    rw [sum_const, card_univ, Fintype.card_fin, smul_eq_mul, eq]

/-- Half of the k incidences per source already forces a cap of order k. -/
theorem halfQuota {t m k B : ℕ} (ht : 0 < t) (hm : 0 < m) (hkm : k ≤ m)
    (reach : t*(m*k) ≤ 2*(t*min (m*k) ((m+k)*B))) : k ≤ 4*B := by
  apply Nat.le_of_mul_le_mul_left _ hm
  apply Nat.le_of_mul_le_mul_left _ ht
  calc
    t*(m*k) ≤ _ := reach
    _ ≤ 2*(t*((m+k)*B)) :=
      Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ (min_le_right _ _))
    _ ≤ 2*(t*((2*m)*B)) := Nat.mul_le_mul_left _
      (Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _ (by omega)))
    _ = t*(m*(4*B)) := by ring

section Dual
variable {R X Y V : Type*} [DecidableEq R]
  [AddCommGroup X] [Module ℝ X] [AddCommGroup Y] [Module ℝ Y]
  [AddCommGroup V] [Module ℝ V]

/-- Deleting S leaves a surjection. Its kernel before deletion can
therefore interpolate each coordinate on S. -/
theorem coordinate (M : (R → ℝ) →ₗ[ℝ] Y) (K : X →ₗ[ℝ] (R → ℝ))
    (nullspace : ∀ v, M v = 0 → ∃ x, K x = v)
    (S : Finset R) (survives : ∀ y, ∃ v, M v = y ∧ ∀ j ∈ S, v j = 0)
    (i : R) : ∃ u, ∀ j ∈ S, K u j = if j=i then 1 else 0 := by
  let e : R → ℝ := fun j => if j=i then 1 else 0
  obtain ⟨v,hv,hz⟩ := survives (M e)
  obtain ⟨u,eq⟩ := nullspace (e-v) (by rw [map_sub, hv, sub_self])
  refine ⟨u, ?_⟩
  intro j hj
  rw [eq, Pi.sub_apply, hz j hj, sub_zero]

/-- Current mixed vectors are independent on any surviving-minor test set.
The injected kernel rows and the signal vector have disjoint spans.
All coefficients of a signed dependence vanish. -/
theorem currentDirections (M : (R → ℝ) →ₗ[ℝ] Y) (K : X →ₗ[ℝ] (R → ℝ))
    (nullspace : ∀ v, M v = 0 → ∃ x, K x = v)
    (S : Finset R) (survives : ∀ y, ∃ v, M v = y ∧ ∀ j ∈ S, v j = 0)
    (row : R → (X →ₗ[ℝ] ℝ)) (rows : ∀ i u, row i u = K u i)
    (Z : (X →ₗ[ℝ] ℝ) →ₗ[ℝ] V) (inj : Function.Injective Z)
    (x : V) (avoid : x ∉ LinearMap.range Z)
    (p l : R → ℝ) (hp : ∀ i ∈ S, p i ≠ 0) (Γ : ℝ) (hΓ : Γ ≠ 0)
    (c : R → ℝ)
    (cancel : ∑ i ∈ S, c i • (p i • (Γ • Z (row i) - l i • x)) = 0) :
    ∀ i ∈ S, c i = 0 := by
  have parts : Z (∑ i ∈ S, (c i * (p i * Γ)) • row i) =
      (∑ i ∈ S, c i * (p i * l i)) • x := by
    simp only [smul_sub, smul_smul, sum_sub_distrib, sub_eq_zero, mul_assoc] at cancel
    simpa only [map_sum, map_smul, sum_smul, mul_assoc] using cancel
  have bz : (∑ i ∈ S, c i * (p i * l i)) = 0 := by
    apply Classical.byContradiction
    intro ne
    apply avoid
    apply ((LinearMap.range Z).smul_mem_iff ne).mp
    exact LinearMap.mem_range.mpr ⟨_,parts⟩
  rw [bz, zero_smul] at parts
  have comb := inj (parts.trans (map_zero Z).symm)
  intro i hi
  obtain ⟨u,value⟩ := coordinate M K nullspace S survives i
  have h := congrArg (fun f : X →ₗ[ℝ] ℝ => f u) comb
  simp only [LinearMap.sum_apply, LinearMap.smul_apply, rows, smul_eq_mul,
    LinearMap.zero_apply] at h
  rw [sum_eq_single_of_mem i hi (fun j hj ne => by rw [value j hj, if_neg ne, mul_zero]),
    value i hi, if_pos rfl, mul_one] at h
  exact (mul_eq_zero.mp h).resolve_right (mul_ne_zero (hp i hi) hΓ)

end Dual

section Realization
variable {t m k B : ℕ} {U V : Type*} [DecidableEq U]
    [AddCommGroup V] [Module ℝ V]

def recipients (E : Finset Edge) (j : ℕ) : Finset ℕ :=
  (E.filter (fun e => e.1 = j)).image Prod.snd

def uses (E : Fin t → Finset Edge) (slot : Fin t → ℕ → U) (u : U) :
    Finset (Σ _ : Fin t, Edge) :=
  (univ.sigma E).filter (fun e => slot e.1 e.2.2 = u)

/-- The same physical slot cannot be counted in different stages.
Labels outside the valid range need not be distinct. -/
theorem physicalCap (E : Fin t → Finset Edge)
    (ok : ∀ h, Fits m (m+k) k B (E h))
    (slot : Fin t → ℕ → U)
    (separate : ∀ h i g l, i < m+k → l < m+k → slot h i = slot g l → h=g ∧ i=l)
    (u : U) : (uses E slot u).card ≤ B := by
  by_cases ne : (uses E slot u).Nonempty
  · obtain ⟨⟨h,e⟩,he⟩ := ne
    obtain ⟨hin,hu⟩ := mem_filter.mp he
    have hi := (mem_sigma.mp hin).2
    let targets := (E h).filter (fun a => a.2 = e.2)
    have same (z : Σ _ : Fin t, Edge) (hz : z ∈ uses E slot u) :
        z.1 = h ∧ z.2 ∈ targets := by
      obtain ⟨zin,zu⟩ := mem_filter.mp hz
      have zi := (mem_sigma.mp zin).2
      obtain ⟨hs,es⟩ := separate z.1 z.2.2 h e.2 ((ok z.1).1 z.2 zi).2
        ((ok h).1 e hi).2 (zu.trans hu.symm)
      exact ⟨hs,mem_filter.mpr ⟨hs ▸ zi,es⟩⟩
    apply le_trans _ ((ok h).2.2 e.2)
    apply card_le_card_of_injOn (fun z : Σ _ : Fin t, Edge => z.2)
      (fun z hz => (same z hz).2)
    rintro ⟨s,a⟩ ha ⟨r,b⟩ hb hab
    have hs : s = h := (same _ ha).1
    have hr : r = h := (same _ hb).1
    change a = b at hab
    rw [hs,hr,hab]
  · rw [not_nonempty_iff_eq_empty.mp ne, card_empty]
    exact Nat.zero_le _

/-- Use one fixed matrix of already allocated totals. Restrict the counted
incidences, leaving the allocation and mixed directions untouched. -/
theorem realize (hk : 0 < k) (slot : Fin t → ℕ → U)
    (separate : ∀ h i g l, i < m+k → l < m+k → slot h i = slot g l → h=g ∧ i=l)
    (pay : Fin t → ℕ → U → ℝ) (threshold : ℝ)
    (funded : ∀ h j i, j < m → i < m+k → threshold < pay h j (slot h i))
    (v : Fin t → ℕ → ℕ → V)
    (indep : ∀ h j, j < m → ∀ S : Finset ℕ, S ⊆ range (m+k) → S.card ≤ k →
      ∀ c : ℕ → ℝ, ∑ i ∈ S, c i • v h j i = 0 → ∀ i ∈ S, c i = 0) :
    ∃ E : Fin t → Finset Edge, (∀ h, Fits m (m+k) k B (E h)) ∧
      (univ.sigma E).card = t * min (m*k) ((m+k)*B) ∧
      (∀ u, (uses E slot u).card ≤ B) ∧
      (∀ h, ∀ e ∈ E h, threshold < pay h e.1 (slot h e.2)) ∧
      (∀ h j, j < m → ∀ c : ℕ → ℝ,
        ∑ i ∈ recipients (E h) j, c i • v h j i = 0 →
        ∀ i ∈ recipients (E h) j, c i = 0) := by
  obtain ⟨E,ok,total⟩ := (exactTotal t m k B hk).2
  refine ⟨E,ok,?_,physicalCap E ok slot separate,?_,?_⟩
  · rw [card_sigma]
    exact total
  · intro h e he
    exact funded h e.1 e.2 ((ok h).1 e he).1 ((ok h).1 e he).2
  · intro h j hj
    refine indep h j hj _ ?_ (card_image_le.trans ((ok h).2.1 j))
    intro i hi
    obtain ⟨e,he,rfl⟩ := mem_image.mp hi
    exact mem_range.mpr ((ok h).1 e (mem_filter.mp he).1).2

end Realization

/-- The lower triangular price update can add any multiple of the
first row to the second. Distinct nodes still give distinct rays. -/
theorem firstTwo (a b t x y r : ℝ) (ha : a ≠ 0) (hb : b ≠ 0)
    (one : a = r*a) (two : b*x + t*a = r*(b*y + t*a)) : x = y := by
  have hr : r = 1 := mul_right_cancel₀ ha (one.symm.trans (one_mul a).symm)
  rw [hr, one_mul] at two
  exact mul_left_cancel₀ hb (add_right_cancel two)

/-- At a nonzero ternary pair the paired-coordinate range is excluded. -/
theorem pairedAvoid {X V : Type*} [AddCommGroup X] [Module ℝ X]
    [AddCommGroup V] [Module ℝ V] (Z : X →ₗ[ℝ] V) (x : V)
    (a b : V → ℝ) (paired : ∀ u, a (Z u) = 2 * b (Z u))
    (ha : a x = -1 ∨ a x = 0 ∨ a x = 1) (hb : b x = -1 ∨ b x = 0 ∨ b x = 1)
    (nz : a x ≠ 0 ∨ b x ≠ 0) : x ∉ LinearMap.range Z := by
  rintro ⟨u,rfl⟩
  have eq := paired u
  rcases ha with h|h|h <;> rcases hb with g|g|g <;>
    first | exact (nz.elim (fun n => n h) (fun n => n g)) | linarith

/-- The normalized group product equals the single surviving product
even when other members of the group have positive scalar payments. -/
theorem groupProduct {R V : Type*} [DecidableEq R]
    [AddCommGroup V] [Module ℝ V]
    (G : Finset R) (i : R) (hi : i ∈ G) (b : ℝ) (p c : R → ℝ)
    (scale : ∀ j ∈ G, b * c j = p j) (d : R → V)
    (others : ∀ j ∈ G, j ≠ i → p j • d j = 0) :
    b • (∑ j ∈ G, c j • d j) = p i • d i := by
  rw [smul_sum]
  simp_rw [smul_smul]
  rw [sum_eq_single_of_mem i hi (fun j hj ne => by rw [scale j hj, others j hj ne]),
      scale i hi]

#print axioms countBy
#print axioms bound
#print axioms pairInjective
#print axioms rowCount
#print axioms colCount
#print axioms attain
#print axioms exactTotal
#print axioms halfQuota
#print axioms coordinate
#print axioms currentDirections
#print axioms physicalCap
#print axioms realize
#print axioms firstTwo
#print axioms pairedAvoid
#print axioms groupProduct
end SharedQuota
