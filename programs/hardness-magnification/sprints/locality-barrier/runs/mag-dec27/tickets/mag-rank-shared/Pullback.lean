import Factor
import Mathlib.Data.Fintype.Pi

/-! Real nonnegative factors for thresholded votes and a shared parity.
The module Factor is the pinned mag-target source. See lean_check.py. -/
namespace SharedParity
open EditedTrees Finset
variable {X Y K L J I : Type} [Fintype K] [Fintype L] [Fintype J] [Fintype I]

theorem scale {A : X → Y → ℝ} (h : Factors K A) (c : ℝ) (hc : 0 ≤ c) :
    Factors K (fun x y => c * A x y) := by
  obtain ⟨u,v,hu,hv,h⟩ := h
  refine ⟨fun x i => c * u x i, v, fun x i => mul_nonneg hc (hu x i), hv, ?_⟩
  intro x y
  simp only [h x y, mul_sum, mul_assoc]

theorem transpose {A : Y → X → ℝ} (h : Factors K A) :
    Factors K (fun x y => A y x) := by
  obtain ⟨u,v,hu,hv,h⟩ := h
  refine ⟨fun x i => v i x, fun i y => u y i, fun x i => hv i x, fun i y => hu y i, ?_⟩
  intro x y
  exact (h y x).trans (sum_congr rfl (fun i _ => mul_comm _ _))

theorem sumFactors (a : I → X → Y → ℝ) (h : ∀ i, Factors K (a i)) :
    Factors (I × K) (fun x y => ∑ i, a i x y) := by
  choose u v hu hv eq using h
  refine ⟨fun x p => u p.1 x p.2, fun p y => v p.1 p.2 y,
    fun x p => hu p.1 x p.2, fun p y => hv p.1 p.2 y, ?_⟩
  intro x y
  simp only [Fintype.sum_prod_type, eq]

theorem rowTypes (r : X → K) (g : K → Y → ℝ) (hg : ∀ k y, 0 ≤ g k y) :
    Factors K (fun x y => g (r x) y) := by
  classical
  refine ⟨fun x k => if k = r x then 1 else 0, g, ?_, hg, ?_⟩
  · intros; dsimp; split <;> norm_num
  · intros; simp [ite_mul]

theorem pad (a : X → Bool) (b : Y → Bool) (i j : Bool) (f : X → Y → ℝ)
    (h : Factors K (fun (x : {x // a x = i}) (y : {y // b y = j}) => f x y)) :
    Factors K (fun x y => if a x = i ∧ b y = j then f x y else 0) := by
  obtain ⟨u,v,hu,hv,h⟩ := h
  refine ⟨fun x k => if hx : a x = i then u ⟨x,hx⟩ k else 0,
          fun k y => if hy : b y = j then v k ⟨y,hy⟩ else 0, ?_, ?_, ?_⟩
  · intro x k
    by_cases hx : a x = i
    · simpa only [dif_pos hx] using hu ⟨x,hx⟩ k
    · simp [hx]
  · intro k y
    by_cases hy : b y = j
    · simpa only [dif_pos hy] using hv k ⟨y,hy⟩
    · simp [hy]
  · intro x y
    by_cases hx : a x = i
    · by_cases hy : b y = j
      · simpa [hx,hy] using h ⟨x,hx⟩ ⟨y,hy⟩
      · simp [hy]
    · simp [hx]

def one (x : Bool) : ℝ := if x then 1 else 0
def wt (u : J → Bool) := ∑ j, one (u j)
def rise (u v : J → Bool) := ∑ j, (1-one (u j)) * one (v j)

theorem riseFactors (u : X → J → Bool) (v : Y → J → Bool) :
    Factors J (fun x y => rise (u x) (v y)) := by
  refine ⟨fun x j => 1 - one (u x j), fun j y => one (v y j), ?_, ?_, by intros; rfl⟩
  · intros; simp only [one]; split <;> norm_num
  · intros; simp only [one]; split <;> norm_num

theorem dist_rise (u v : J → Bool) : dist u v = rise u v + rise v u := by
  unfold dist rise
  rw [← sum_add_distrib]
  refine sum_congr rfl (fun j _ => ?_)
  cases u j <;> cases v j <;> norm_num [mismatch,one]

theorem wt_rise (u v : J → Bool) : wt u - wt v = rise v u - rise u v := by
  unfold wt rise
  rw [← sum_sub_distrib, ← sum_sub_distrib]
  refine sum_congr rfl (fun j _ => ?_)
  ring

theorem distFactors (u : X → J → Bool) (v : Y → J → Bool) :
    Factors (J ⊕ J) (fun x y => dist (u x) (v y)) := by
  simp only [dist_rise]
  exact addFactors (riseFactors u v) (transpose (riseFactors v u))

theorem highLow (u : X → J → Bool) (v : Y → J → Bool) (c γ : ℝ)
    (hu : ∀ x, c + γ ≤ wt (u x)) (hv : ∀ y, wt (v y) ≤ c) :
    Factors ((J ⊕ Unit) ⊕ Unit) (fun x y => dist (u x) (v y) - γ) := by
  have r := singleFactor (fun x => wt (u x) - (c+γ)) (fun _ : Y => (1:ℝ))
    (fun x => sub_nonneg.mpr (hu x)) (fun _ => zero_le_one)
  have d := singleFactor (fun _ : X => (1:ℝ)) (fun y => c - wt (v y))
    (fun _ => zero_le_one) (fun y => sub_nonneg.mpr (hv y))
  have h := addFactors (addFactors (scale (riseFactors u v) 2 (by norm_num)) r) d
  convert h using 1
  funext x y
  simp only [mul_one, one_mul]
  linarith [dist_rise (u x) (v y), wt_rise (u x) (v y)]

abbrev VoteTerms (J : Type) :=
  ((J ⊕ J) ⊕ (J ⊕ J)) ⊕ (((J ⊕ Unit) ⊕ Unit) ⊕ ((J ⊕ Unit) ⊕ Unit))

/-- The cuts for opposite orientations may differ. This permits a row-only margin. -/
structure Cuts (u : X → J → Bool) (v : Y → J → Bool)
    (a : X → Bool) (b : Y → Bool) (γ : ℝ) where
  left : ℝ
  right : ℝ
  xHigh : ∀ x, a x = true → left + γ ≤ wt (u x)
  yLow : ∀ y, b y = false → wt (v y) ≤ left
  yHigh : ∀ y, b y = true → right + γ ≤ wt (v y)
  xLow : ∀ x, a x = false → wt (u x) ≤ right

/-- Only rows have a margin. The column may lie exactly on the threshold. -/
noncomputable def marginCuts (u : X → J → Bool) (v : Y → J → Bool)
    (a : X → Bool) (b : Y → Bool) (r γ : ℝ)
    (ha : ∀ x, a x = true ↔ r ≤ wt (u x))
    (hb : ∀ y, b y = true ↔ r ≤ wt (v y))
    (gap : ∀ x, γ ≤ |wt (u x) - r|) : Cuts u v a b γ where
  left := r
  right := r - γ
  xHigh x hx := by
    have h := gap x
    rw [abs_of_nonneg (sub_nonneg.mpr ((ha x).mp hx))] at h
    linarith
  yLow y hy := by
    have h := hb y
    simp [hy] at h
    exact le_of_lt h
  yHigh y hy := by linarith [(hb y).mp hy]
  xLow x hx := by
    have h := ha x
    simp [hx] at h
    have z := gap x
    rw [abs_of_nonpos (sub_nonpos.mpr (le_of_lt h))] at z
    linarith

theorem vote (u : X → J → Bool) (v : Y → J → Bool)
    (a : X → Bool) (b : Y → Bool) (γ : ℝ) (c : Cuts u v a b γ) :
    Factors (VoteTerms J) (fun x y => dist (u x) (v y) - γ * mismatch (a x) (b y)) := by
  let f := fun x y => dist (u x) (v y)
  have sameLabel (i : Bool) := pad a b i i f
    (distFactors (fun x : {x // a x = i} => u x.val) (fun y : {y // b y = i} => v y.val))
  have lr := pad a b true false (fun x y => f x y - γ)
    (highLow (fun x : {x // a x = true} => u x.val) (fun y : {y // b y = false} => v y.val) c.left γ
      (fun x => c.xHigh x.val x.property) (fun y => c.yLow y.val y.property))
  have rl := pad a b false true (fun x y => dist (v y) (u x) - γ)
    (transpose (highLow (fun y : {y // b y = true} => v y.val) (fun x : {x // a x = false} => u x.val) c.right γ
      (fun y => c.yHigh y.val y.property) (fun x => c.xLow x.val x.property)))
  have h := addFactors (addFactors (sameLabel false) (sameLabel true)) (addFactors lr rl)
  change Factors (((J ⊕ J) ⊕ (J ⊕ J)) ⊕ (((J ⊕ Unit) ⊕ Unit) ⊕ ((J ⊕ Unit) ⊕ Unit))) _
  convert h using 1
  funext x y
  have flip : dist (v y) (u x) = dist (u x) (v y) := by
    rw [dist_rise, dist_rise, add_comm]
  cases ha : a x <;> cases hb : b y <;> simp [ha,hb,mismatch,f,flip]

abbrev Gates (J : Type) := J × (Bool × Bool)

def combine (a b : J → Bool) : J → Bool := fun j => a j ^^ b j

theorem xorFactors (u w : X → J → Bool) (v z : Y → J → Bool) :
    Factors (Gates J) (fun x y => dist (u x) (v y) + dist (w x) (z y) -
      dist (combine (u x) (w x)) (combine (v y) (z y))) := by
  let a := fun j x => (u x j,w x j)
  let g := fun j (p : Bool × Bool) y =>
    mismatch p.1 (v y j) + mismatch p.2 (z y j) - mismatch (p.1 ^^ p.2) (v y j ^^ z y j)
  have pos (j : J) (p : Bool × Bool) (y : Y) : 0 ≤ g j p y := by
    unfold g
    rcases p with ⟨f,b⟩
    cases f <;> cases b <;> cases v y j <;> cases z y j <;> norm_num [mismatch]
  have h := sumFactors (fun j x y => g j (a j x) y)
    (fun j => rowTypes (a j) (g j) (pos j))
  convert h using 1
  funext x y
  simp only [g,a,dist,combine,sum_sub_distrib,sum_add_distrib]

abbrev PairTerms (L I J : Type) := (L ⊕ L) ⊕ (I × Gates J)

/-- The decomposition hypothesis is the partition into unmatched entries
and the two endpoints of each sampled pair, in both input tables. -/
theorem pairSlack (H : X → Y → ℝ)
    (l : X → L → Bool) (r : Y → L → Bool)
    (u w : X → I → J → Bool) (v z : Y → I → J → Bool)
    (partition : ∀ x y, H x y = dist (l x) (r y) +
      ∑ i, (dist (u x i) (v y i) + dist (w x i) (z y i))) :
    Factors (PairTerms L I J) (fun x y => H x y -
      ∑ i, dist (combine (u x i) (w x i)) (combine (v y i) (z y i))) := by
  have h := sumFactors (fun i x y => dist (u x i) (v y i) + dist (w x i) (z y i) -
      dist (combine (u x i) (w x i)) (combine (v y i) (z y i)))
    (fun i => xorFactors (fun x => u x i) (fun x => w x i) (fun y => v y i) (fun y => z y i))
  convert addFactors (distFactors l r) h using 1
  funext x y
  rw [partition, sum_sub_distrib, add_sub_assoc]

theorem voteSlack (H : X → Y → ℝ) (γ : ℝ)
    (u : X → I → J → Bool) (v : Y → I → J → Bool)
    (a : X → I → Bool) (b : Y → I → Bool)
    (c : ∀ i, Cuts (fun x => u x i) (fun y => v y i) (fun x => a x i) (fun y => b y i) γ)
    (pair : Factors K (fun x y => H x y - ∑ i, dist (u x i) (v y i))) :
    Factors (K ⊕ (I × VoteTerms J)) (fun x y => H x y - γ * dist (a x) (b y)) := by
  have h := sumFactors (fun i x y => dist (u x i) (v y i) - γ * mismatch (a x i) (b y i))
    (fun i => vote _ _ _ _ _ (c i))
  convert addFactors pair h using 1
  funext x y
  rw [sum_sub_distrib, dist, mul_sum]
  ring

theorem maskSlack [DecidableEq I] (u : X → J → Bool) (v : Y → J → Bool)
    (a : X → I → Bool) (b : Y → I → Bool)
    (mask : (I → Bool) → J → Bool) (q : ℝ)
    (lip : ∀ l r, dist (mask l) (mask r) ≤ q * dist l r) :
    Factors ((I → Bool) ⊕ Gates J)
      (fun x y => dist (u x) (v y) + q * dist (a x) (b y) -
        dist (combine (u x) (mask (a x))) (combine (v y) (mask (b y)))) := by
  let g := fun l y => q * dist l (b y) - dist (mask l) (mask (b y))
  have h := rowTypes a g (fun l y => sub_nonneg.mpr (lip l (b y)))
  convert addFactors h (xorFactors u (fun x => mask (a x)) v (fun y => mask (b y))) using 1
  funext x y
  unfold g
  ring

variable {R : Type} [Fintype R]

/-- Equation (3). Inputs are factors for the vote slack, mask slack and
normalized shifted rectangle. No relation between the two input sets
other than these exact matrix identities is needed. -/
theorem pullback (H D P : X → Y → ℝ) (q γ δ ε : ℝ) (hq : 0 ≤ q) (hg : 0 < γ)
    (cost : (1 + q/γ) * ε ≤ δ)
    (votes : Factors K (fun x y => H x y - γ * D x y))
    (mask : Factors L (fun x y => H x y + q * D x y - P x y))
    (norm : Factors R (fun x y => P x y - δ)) :
    Factors (((K ⊕ L) ⊕ R) ⊕ Unit) (fun x y => H x y - ε) := by
  have hp := div_nonneg hq (le_of_lt hg)
  have hU : 0 < 1 + q/γ := by linarith
  have extra := singleFactor (fun _ : X => δ - (1 + q/γ)*ε) (fun _ : Y => (1:ℝ))
    (fun _ => sub_nonneg.mpr cost) (fun _ => zero_le_one)
  have r := addFactors (addFactors (addFactors (scale votes _ hp) mask) norm) extra
  convert scale r _ (le_of_lt (inv_pos.mpr hU)) using 1
  funext x y
  rw [eq_inv_mul_iff_mul_eq₀ hU.ne']
  simp only [mul_one]
  rw [mul_sub (q/γ), ← mul_assoc (q/γ) γ, div_mul_cancel₀ q hg.ne']
  ring

variable {M A S : Type} [Fintype M] [Fintype A] [DecidableEq A]

abbrev TreeTerms (M A K : Type) := (((M × (A ⊕ Unit)) ⊕ Unit) ⊕ K) ⊕ K

/-- One root term for each correction mask. The edit terms work for all masks. -/
theorem normalized (c x : X → K → Bool) (y : Y → K → Bool)
    (pick : X → M) (p : M → S → Y → ℝ) (s : S)
    (v : M → A → Y → ℝ) (u : X → A → ℝ) (t δ : ℝ)
    (hx : ∀ r, dist (c r) (x r) ≤ t)
    (hp : ∀ m j, t + δ ≤ p m s j)
    (hv : ∀ m i j, 0 ≤ v m i j)
    (tr : ∀ r, Trace (p (pick r)) (v (pick r)) s (fun j => dist (c r) (y j)) (u r)) :
    Factors (TreeTerms M A K) (fun r j => dist (x r) (y j) - δ) := by
  classical
  have action : Factors (M × (A ⊕ Unit))
      (fun r j => dist (c r) (y j) - (t + δ)) := by
    let row := fun r (a : A ⊕ Unit) => Sum.elim (u r) (fun _ => (1:ℝ)) a
    let col := fun m (a : A ⊕ Unit) j => Sum.elim (fun i => v m i j)
      (fun _ => p m s j - (t + δ)) a
    refine ⟨fun r q => if q.1 = pick r then row r q.2 else 0,
      fun q j => col q.1 q.2 j, ?_, ?_, ?_⟩
    · rintro r ⟨m,a⟩
      dsimp only
      split
      · cases a with
        | inl i => exact (telescope (tr r)).1 i
        | inr _ => exact zero_le_one
      · exact le_rfl
    · rintro ⟨m,a⟩ j
      cases a with
      | inl i => exact hv m i j
      | inr _ => exact sub_nonneg.mpr (hp m j)
    · intro r j
      simp [Fintype.sum_prod_type, Fintype.sum_sum_type, ite_mul, row, col]
      linarith [(telescope (tr r)).2 j]
  have spare := singleFactor (fun r => t - dist (c r) (x r)) (fun _ : Y => (1:ℝ))
    (fun r => sub_nonneg.mpr (hx r)) (fun _ => zero_le_one)
  have h := addFactors (addFactors (addFactors action spare)
    (repairFactors false c x y)) (repairFactors true c x y)
  convert h using 1
  funext r j
  rw [correct (c r) (x r) (y j), mul_one]
  ring

omit [DecidableEq A] in
theorem treeWidth :
    Fintype.card (TreeTerms M A K) =
      2 * Fintype.card K + 1 + Fintype.card M * (Fintype.card A + 1) := by
  simp only [TreeTerms, Fintype.card_sum, Fintype.card_prod, Fintype.card_unit]
  ring

theorem width [DecidableEq I] (N : ℕ)
    (parts : Fintype.card L + 2 * Fintype.card I * Fintype.card J = N)
    (entries : Fintype.card K = N) (masks : 2 ^ Fintype.card I = N) :
    Fintype.card ((((PairTerms L I J ⊕ (I × VoteTerms J)) ⊕
      ((I → Bool) ⊕ Gates K)) ⊕ R) ⊕ Unit) =
    Fintype.card R + 7 * N + Fintype.card I * (6 * Fintype.card J + 4) + 1 := by
  simp only [PairTerms, VoteTerms, Gates, Fintype.card_sum, Fintype.card_prod,
    Fintype.card_fun, Fintype.card_unit, Fintype.card_bool, entries, masks]
  rw [← parts]
  ring

abbrev Terms (I J K L M A : Type) :=
  (((PairTerms L I J ⊕ (I × VoteTerms J)) ⊕
    ((I → Bool) ⊕ Gates K)) ⊕ TreeTerms M A K) ⊕ Unit

/-- One block, starting from the partition of raw distances, the two vote
cuts, the mask Lipschitz bound, and the action traces of normalized centers. -/
theorem block [DecidableEq I] (x : X → K → Bool) (y : Y → K → Bool)
    (l : X → L → Bool) (r : Y → L → Bool)
    (u w : X → I → J → Bool) (v z : Y → I → J → Bool)
    (a : X → I → Bool) (b : Y → I → Bool)
    (mask : (I → Bool) → K → Bool) (q γ t δ ε : ℝ)
    (c : X → K → Bool) (pick : X → M) (p : M → S → Y → ℝ) (s : S)
    (costs : M → A → Y → ℝ) (counts : X → A → ℝ)
    (partition : ∀ i j, dist (x i) (y j) = dist (l i) (r j) +
      ∑ k, (dist (u i k) (v j k) + dist (w i k) (z j k)))
    (cuts : ∀ k, Cuts (fun i => combine (u i k) (w i k))
      (fun j => combine (v j k) (z j k)) (fun i => a i k) (fun j => b j k) γ)
    (lip : ∀ i j, dist (mask i) (mask j) ≤ q * dist i j)
    (hx : ∀ i, dist (c i) (combine (x i) (mask (a i))) ≤ t)
    (hp : ∀ m j, t + δ ≤ p m s j)
    (hv : ∀ m k j, 0 ≤ costs m k j)
    (tr : ∀ i, Trace (p (pick i)) (costs (pick i)) s
      (fun j => dist (c i) (combine (y j) (mask (b j)))) (counts i))
    (hq : 0 ≤ q) (hg : 0 < γ) (cost : (1 + q/γ) * ε ≤ δ) :
    Factors (Terms I J K L M A) (fun i j => dist (x i) (y j) - ε) := by
  let H := fun i j => dist (x i) (y j)
  let D := fun i j => dist (a i) (b j)
  let xn := fun i => combine (x i) (mask (a i))
  let yn := fun j => combine (y j) (mask (b j))
  have h := pairSlack H l r u w v z partition
  have vs := voteSlack H γ (fun i k => combine (u i k) (w i k))
    (fun j k => combine (v j k) (z j k)) a b cuts h
  have norm := normalized c xn yn pick p s costs counts t δ hx hp hv tr
  exact pullback H D (fun i j => dist (xn i) (yn j)) q γ δ ε hq hg cost vs
    (maskSlack x y a b mask q lip) norm

#print axioms block
#print axioms marginCuts
#print axioms pairSlack
#print axioms voteSlack
#print axioms maskSlack
#print axioms normalized
#print axioms treeWidth
#print axioms pullback
#print axioms width
end SharedParity
