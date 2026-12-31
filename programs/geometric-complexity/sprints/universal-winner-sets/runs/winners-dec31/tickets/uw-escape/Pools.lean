import Mathlib.Analysis.NormedSpace.HahnBanach.Separation
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

/-! Checks of the restricted price tests. All sets below live in output space. -/
namespace Overmarked

/-- Keep one bucket outside all collision sets. The prime-pair estimate is an input. -/
theorem spare {P X : Type*} [DecidableEq P] (primes : Finset P) (pool : Finset X)
    (bad : X → Finset P) (b : ℕ) (small : ∀ x ∈ pool, (bad x).card ≤ b)
    (room : pool.card * b < primes.card) :
    ∃ p ∈ primes, ∀ x ∈ pool, p ∉ bad x := by
  have h := (Finset.card_biUnion_le_card_mul pool bad b small).trans_lt room
  obtain ⟨p, hp, hm⟩ := Finset.exists_mem_not_mem_of_card_lt_card h
  exact ⟨p, hp, fun x hx hx' => hm (Finset.mem_biUnion.mpr ⟨x, hx, hx'⟩)⟩

/-- The exact reader in TRANSFER, with a common open margin on both alphabets. -/
theorem bands {T z : ℝ} (lo : 1 - 1/64 < T) (hi : T < 1 + 1/64) :
    (-1/8 - 1/64 < z → min T (max 0 (2*T + 4*z)) = T) ∧
    (z < -9/16 + 1/64 → min T (max 0 (2*T + 4*z)) = 0) := by
  constructor
  · intro hz
    exact min_eq_left (le_trans (by linarith) (le_max_right _ _))
  · intro hz
    rw [max_eq_left (by linarith : 2*T + 4*z ≤ 0), min_eq_right (by linarith : 0 ≤ T)]

/-- B indexes only the marked buckets. Each reports the union of the bits of its occupants.
    Any later validation of a word is represented by membership in V. -/
def reported {X I B : Type*} (bits : X → Set I) (block : B → Set X) (V : Set X) : Set X :=
  {x | x ∈ V ∧ ∃ b, bits x = {i | ∃ y ∈ block b, i ∈ bits y}}

theorem survivors {X I B : Type*} (bits : X → Set I) (block : B → Set X) (V P : Set X)
    (privateCopy : ∀ x ∈ P ∩ V, ∃ b, block b = {x}) :
    P ∩ V ⊆ reported bits block V ∧ reported bits block V ⊆ V := by
  refine ⟨?_, fun _ hx => hx.1⟩
  rintro x ⟨xp, xv⟩
  obtain ⟨b, hb⟩ := privateCopy x ⟨xp, xv⟩
  exact ⟨xv, b, by simp [hb]⟩

/-- Separate payments or bounded multiplicity would bound the number of tests. -/
theorem reuse {I Row : Type*} [DecidableEq I] (tests : Finset I) (rows : Finset Row)
    (charged : Row → Finset I) (m : ℕ) (covered : ∀ i ∈ tests, ∃ r ∈ rows, i ∈ charged r)
    (large : rows.card * m < tests.card) : ∃ r ∈ rows, m < (charged r).card := by
  by_contra! small
  obtain ⟨i, hi, absent⟩ := spare tests rows charged m small large
  obtain ⟨r, hr, paid⟩ := covered i hi
  exact absent r hr paid

open scoped Pointwise
variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

def Attains (K : Set E) (v : (E →L[ℝ] ℝ)) (a : ℝ) : Prop :=
  (∃ x ∈ K, v x = a) ∧ ∀ x ∈ K, v x ≤ a

def face (K : Set E) (v : (E →L[ℝ] ℝ)) : Set E :=
  {x | x ∈ K ∧ ∀ y ∈ K, v y ≤ v x}

variable {K H R Q : Set E} {w : (E →L[ℝ] ℝ)}

/-- Pointwise transfer from candidate scores to target support.
    K is the set of word vectors (possibly restricted by a bucket deletion). -/
theorem pool_support {A P : Set E} {a b : ℝ} (pa : P ⊆ A) (ak : A ⊆ K)
    (outside : ∀ x ∈ K, x ∉ P → ∃ y ∈ P, w x ≤ w y)
    (ca : Attains A w a) (qb : Attains Q w b) (rab : Attains R w (a+b)) :
    ∃ h, Attains R w h ∧ Attains (convexHull ℝ K + Q) w h := by
  have bound : K ⊆ {x | w x ≤ a} := by
    intro x hx
    by_cases hp : x ∈ P
    · exact ca.2 x (pa hp)
    · obtain ⟨y, hy, le⟩ := outside x hx hp
      exact le.trans (ca.2 y (pa hy))
  have hull : convexHull ℝ K ⊆ {x | w x ≤ a} :=
    convexHull_min bound (convex_halfSpace_le w.toLinearMap.isLinear a)
  refine ⟨a+b, rab, ?_, ?_⟩
  · obtain ⟨x, hx, ex⟩ := ca.1
    obtain ⟨q, hq, eq⟩ := qb.1
    exact ⟨x+q, Set.add_mem_add (subset_convexHull ℝ K (ak hx)) hq,
      by rw [map_add, ex, eq]⟩
  · rintro _ ⟨x, hx, q, hq, rfl⟩
    rw [map_add]
    exact add_le_add (hull hx : w x ≤ a) (qb.2 q hq)

/-- Center equality and one positive step per direction suffice. -/
def LocalEq (K H : Set E) (w : (E →L[ℝ] ℝ)) : Prop :=
  (∃ a, Attains K w a ∧ Attains H w a) ∧
  ∀ d : (E →L[ℝ] ℝ), ∃ t : ℝ, 0 < t ∧ ∃ a, Attains K (w + t • d) a ∧ Attains H (w + t • d) a

theorem one_side (ch : Convex ℝ H) (cl : IsClosed H) (same : LocalEq K H w) :
    face K w ⊆ face H w := by
  rintro x ⟨hx, top⟩
  obtain ⟨a, ⟨⟨y, hy, ey⟩, _⟩, ha⟩ := same.1
  have dominates : ∀ z ∈ H, w z ≤ w x := fun z hz =>
    (ha.2 z hz).trans (ey ▸ top y hy)
  refine ⟨?_, dominates⟩
  by_contra miss
  obtain ⟨d, u, left, right⟩ := geometric_hahn_banach_closed_point ch cl miss
  obtain ⟨t, ht, b, kb, ⟨⟨z, hz, eq⟩, _⟩⟩ := same.2 d
  have strict : (w + t • d) z < (w + t • d) x := by
    change w z + t * d z < w x + t * d x
    exact add_lt_add_of_le_of_lt (dominates z hz) (mul_lt_mul_of_pos_left ((left z hz).trans right) ht)
  exact (not_lt_of_ge (kb.2 x hx)) (eq ▸ strict)

theorem sum_faces : face (K + Q) w = face K w + face Q w := by
  ext z
  constructor
  · rintro ⟨⟨x, hx, q, hq, rfl⟩, best⟩
    refine ⟨x, ⟨hx, ?_⟩, q, ⟨hq, ?_⟩, rfl⟩
    · intro y hy
      simpa only [map_add, add_le_add_iff_right] using best (y+q) (Set.add_mem_add hy hq)
    · intro y hy
      simpa only [map_add, add_le_add_iff_left] using best (x+y) (Set.add_mem_add hx hy)
  · rintro ⟨x, ⟨hx, tx⟩, q, ⟨hq, tq⟩, rfl⟩
    refine ⟨Set.add_mem_add hx hq, ?_⟩
    rintro _ ⟨y, hy, p, hp, rfl⟩
    rw [map_add, map_add]
    exact add_le_add (tx y hy) (tq p hp)

theorem both_sides (cr : Convex ℝ R) (sr : IsClosed R)
    (cs : Convex ℝ (K + Q)) (ss : IsClosed (K + Q)) (same : LocalEq R (K + Q) w) :
    face R w = face K w + face Q w := by
  rw [← sum_faces]
  apply Set.Subset.antisymm (one_side cs ss same)
  refine one_side cr sr ⟨?_, ?_⟩
  · obtain ⟨a, ha, hb⟩ := same.1
    exact ⟨a, hb, ha⟩
  · intro d
    obtain ⟨t, ht, a, ha, hb⟩ := same.2 d
    exact ⟨t, ht, a, hb, ha⟩

/-- An optimizer of the added face in the rejected indicator direction
    witnesses the failure even with arbitrary hidden ties. -/
theorem missing {x q : E} (d : (E →L[ℝ] ℝ)) (hx : x ∈ face K w) (hq : q ∈ face Q w)
    (maxq : ∀ p ∈ face Q w, d p ≤ d q) (bit : d x = 1)
    (none : ∀ y ∈ face H w, d y = 0) (cut : face R w = face H w + face Q w) :
    x + q ∈ face K w + face Q w ∧ x + q ∉ face R w := by
  refine ⟨Set.add_mem_add hx hq, ?_⟩
  rw [cut]
  rintro ⟨y, hy, p, hp, eq⟩
  have he := congrArg d eq
  rw [map_add, map_add, bit, none y hy] at he
  linarith [maxq p hp]

#print axioms spare
#print axioms bands
#print axioms survivors
#print axioms reuse
#print axioms pool_support
#print axioms both_sides
#print axioms missing
end Overmarked
