import Mathlib.LinearAlgebra.Pi
import Mathlib.Data.Finset.Max
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/- Equal normal fans after an arbitrary common projection. We compare feasible
   directions directly, without using the circuit or the support formula. -/
namespace ProjectedFaces

abbrev Vec (n : ℕ) := Fin n → ℝ
variable {n : ℕ} (A : Fin n → Vec n →ₗ[ℝ] ℝ) (b : Vec n)

noncomputable def width (x : Vec n) (i : Fin n) := b i + A i x

def Inside (x : Vec n) := ∀ i, 0 ≤ x i ∧ x i ≤ width A b x i

structure Strict : Prop where
  suffix : ∀ i x y, (∀ j, i < j → x j = y j) → A i x = A i y
  pos : ∀ i x, (∀ j, i < j → 0 ≤ x j ∧ x j ≤ width A b x j) →
    0 < width A b x i

variable {A b} {c : Vec n}

/-- Every pattern of relative positions is attained, including endpoints. -/
theorem realize (h : Strict A b) (f : Vec n) (hf : ∀ i, 0 ≤ f i ∧ f i ≤ 1) :
    ∃ x, Inside A b x ∧ ∀ i, x i = f i * width A b x i := by
  have go : ∀ m : ℕ, m ≤ n → ∃ x : Vec n, ∀ j : Fin n, n ≤ m + j.val →
      (0 ≤ x j ∧ x j ≤ width A b x j) ∧ x j = f j * width A b x j := by
    intro m
    induction m with
    | zero => exact fun _ => ⟨0, fun j hj => by omega⟩
    | succ m ih =>
      intro hm
      obtain ⟨x, hx⟩ := ih (by omega)
      let i : Fin n := ⟨n - (m+1), by omega⟩
      have hi : i.val = n - (m+1) := rfl
      have hu := h.pos i x fun j hj => (hx j (by omega)).1
      let y : Vec n := fun j => if j = i then f i * width A b x i else x j
      have later : ∀ j, i < j → y j = x j := by
        intro j hj
        simp only [y, if_neg (ne_of_gt hj)]
      refine ⟨y, ?_⟩
      intro j hj
      have hij : i ≤ j := by omega
      have hw : width A b y j = width A b x j := by
        unfold width
        rw [h.suffix j y x fun l hl => later l (lt_of_le_of_lt hij hl)]
      rw [hw]
      rcases hij.eq_or_lt with he | hl
      · subst j
        have hy : y i = f i * width A b x i := if_pos rfl
        rw [hy]
        exact ⟨⟨mul_nonneg (hf i).1 hu.le, mul_le_of_le_one_left hu.le (hf i).2⟩, rfl⟩
      · rw [later j hl]
        exact hx j (by omega)
  obtain ⟨x, hx⟩ := go n le_rfl
  exact ⟨x, fun i => (hx i (by omega)).1, fun i => (hx i (by omega)).2⟩

def Same (A : Fin n → Vec n →ₗ[ℝ] ℝ) (b c x y : Vec n) :=
  ∀ i, (x i = 0 ↔ y i = 0) ∧ (x i = width A b x i ↔ y i = width A c y i)

theorem matchPoint (hb : Strict A b) (hc : Strict A c) {x : Vec n} (hx : Inside A b x) :
    ∃ y, Inside A c y ∧ Same A b c x y := by
  have px (i) := hb.pos i x fun j _ => hx j
  let f : Vec n := fun i => x i / width A b x i
  have hf : ∀ i, 0 ≤ f i ∧ f i ≤ 1 := fun i =>
    ⟨div_nonneg (hx i).1 (px i).le, (div_le_one (px i)).mpr (hx i).2⟩
  obtain ⟨y, hy, hfy⟩ := realize hc f hf
  refine ⟨y, hy, ?_⟩
  intro i
  have py := hc.pos i y fun j _ => hy j
  have hy1 : y i = width A c y i ↔ f i = 1 := by
    rw [hfy i]
    exact ⟨fun e => mul_right_cancel₀ py.ne' (e.trans (one_mul _).symm),
      fun e => by rw [e, one_mul]⟩
  rw [hy1, hfy i]
  simp [f, mul_eq_zero, div_eq_zero_iff, (px i).ne', py.ne', div_eq_one_iff_eq (px i).ne']

/-- Finitely many slack coordinates stay feasible for sufficiently small
    positive steps when the direction is nonnegative at every tight row. -/
theorem small {I : Type} [Fintype I] (s d : I → ℝ)
    (hs : ∀ i, 0 ≤ s i) (hd : ∀ i, s i = 0 → 0 ≤ d i) :
    ∃ r : ℝ, 0 < r ∧ ∀ t, 0 < t → t ≤ r → ∀ i, 0 ≤ s i + t * d i := by
  classical
  let bad := Finset.univ.filter fun i => d i < 0
  by_cases h : bad.Nonempty
  · obtain ⟨i, hi, hm⟩ := bad.exists_min_image (fun i => s i / -d i) h
    have hdi : d i < 0 := (Finset.mem_filter.mp hi).2
    have hsi : 0 < s i := (hs i).lt_of_ne fun e => (not_le_of_gt hdi) (hd i e.symm)
    refine ⟨_, div_pos hsi (neg_pos.mpr hdi), ?_⟩
    intro t ht htm j
    rcases lt_or_ge (d j) 0 with hj | hj
    · have ha := (le_div_iff₀ (neg_pos.mpr hj)).mp
        (htm.trans (hm j (Finset.mem_filter.mpr ⟨Finset.mem_univ _, hj⟩)))
      rw [mul_neg] at ha
      linarith
    · exact add_nonneg (hs j) (mul_nonneg ht.le hj)
  · refine ⟨1, one_pos, ?_⟩
    intro t ht _ j
    have hj : 0 ≤ d j := le_of_not_gt fun hneg =>
      h ⟨j, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hneg⟩⟩
    exact add_nonneg (hs j) (mul_nonneg ht.le hj)

/-- A displacement from y to another feasible point can be taken at x
    after positive rescaling when their active endpoint patterns agree. -/
theorem move {x y z : Vec n} (hx : Inside A b x)
    (same : Same A b c x y) (hz : Inside A c z) :
    ∃ t : ℝ, 0 < t ∧ Inside A b (x + t • (z - y)) := by
  obtain ⟨r, hr, hl⟩ := small x (z-y) (fun i => (hx i).1) (by
    intro i hi
    simp only [Pi.sub_apply, (same i).1.mp hi, sub_zero]
    exact (hz i).1)
  obtain ⟨s, hs, hu⟩ := small (fun i => width A b x i - x i)
      (fun i => A i (z-y) - (z i - y i)) (fun i => sub_nonneg.mpr (hx i).2) (by
    intro i hi
    have he := (same i).2.mp (sub_eq_zero.mp hi).symm
    have he' := (hz i).2
    unfold width at he he'
    change 0 ≤ A i (z - y) - (z i - y i)
    rw [map_sub]
    linarith)
  let t := min r s
  have ht : 0 < t := lt_min hr hs
  refine ⟨t, ht, ?_⟩
  intro i
  constructor
  · exact hl t ht (min_le_left _ _) i
  · have h := hu t ht (min_le_right _ _) i
    simp only [width, Pi.add_apply, Pi.smul_apply, Pi.sub_apply,
      map_add, map_smul, smul_eq_mul, mul_sub] at h ⊢
    linarith

def Wins (A : Fin n → Vec n →ₗ[ℝ] ℝ) (b : Vec n) (u : Vec n →ₗ[ℝ] ℝ) (x : Vec n) :=
  ∀ z, Inside A b z → u z ≤ u x

theorem transfer {x y : Vec n} {u : Vec n →ₗ[ℝ] ℝ}
    (hx : Inside A b x) (same : Same A b c x y) (h : Wins A b u x) :
    Wins A c u y := by
  intro z hz
  obtain ⟨t, ht, hstep⟩ := move hx same hz
  have hle := h _ hstep
  rw [map_add, map_smul, map_sub, smul_eq_mul] at hle
  by_contra! hgt
  exact (not_le_of_gt (lt_add_of_pos_right _ (mul_pos ht (sub_pos.mpr hgt)))) hle

variable {W : Type} [AddCommGroup W] [Module ℝ W]

/-- The full exposed face of the image, with no selection of a lift. -/
def face (A : Fin n → Vec n →ₗ[ℝ] ℝ) (b : Vec n) (p : Vec n →ₗ[ℝ] W)
    (u : W →ₗ[ℝ] ℝ) : Set W :=
  {w | (∃ x, Inside A b x ∧ p x = w) ∧ ∀ z, Inside A b z → u (p z) ≤ u w}

theorem member {p : Vec n →ₗ[ℝ] W} {u : W →ₗ[ℝ] ℝ}
    {x : Vec n} (hx : Inside A b x) :
    p x ∈ face A b p u ↔ Wins A b (u.comp p) x :=
  ⟨fun h => h.2, fun h => ⟨⟨x, hx, rfl⟩, h⟩⟩

theorem carry (hb : Strict A b) (hc : Strict A c) {p : Vec n →ₗ[ℝ] W}
    {u v : W →ₗ[ℝ] ℝ} (h : face A c p u ⊆ face A c p v) :
    face A b p u ⊆ face A b p v := by
  rintro _ ⟨⟨x, hx, rfl⟩, hwin⟩
  obtain ⟨y, hy, hxy⟩ := matchPoint hb hc hx
  have hyu : p y ∈ face A c p u := (member hy).mpr (transfer hx hxy hwin)
  have hyx : Same A c b y x := fun i => ⟨(hxy i).1.symm, (hxy i).2.symm⟩
  exact (member hx).mpr (transfer hy hyx ((member hy).mp (h hyu)))

/-- Fixing u, both sides describe the same closed normal cone in v.
    This includes rank-deficient p and the identity projection. -/
theorem projectedFans (hb : Strict A b) (hc : Strict A c) (p : Vec n →ₗ[ℝ] W)
    (u v : W →ₗ[ℝ] ℝ) :
    face A b p u ⊆ face A b p v ↔ face A c p u ⊆ face A c p v :=
  ⟨carry hc hb, carry hb hc⟩

#print axioms realize
#print axioms matchPoint
#print axioms move
#print axioms transfer
#print axioms projectedFans

end ProjectedFaces
