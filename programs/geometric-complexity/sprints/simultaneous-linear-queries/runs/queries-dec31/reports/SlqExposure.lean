import SlqStep
import Mathlib.Analysis.Convex.Combination

/- Keep both orders of each pair, with the singles on the diagonal.
   All maps below preserve this redundant embedding of the hull. -/
namespace SlqExposure
open SlqQuery SlqCheck SlqStep Finset
open scoped Pointwise
noncomputable section

abbrev Word (A : Type) := A → Bool
abbrev Point (A : Type) := A → A → ℝ
abbrev Bank (u : ℕ) (A : Type) := Fin u ⊕ (Fin u ⊕ A)
abbrev Parent (u r : ℕ) (A : Type) := Bank u (Fin r ⊕ A)
variable {A B : Type} {u r : ℕ}

def bit (x : Bool) : ℝ := if x then 1 else 0
def ver (w : Word A) : Point A := fun i j => bit (w i) * bit (w j)
def pull (ι : B → A) : Point A →ₗ[ℝ] Point B where
  toFun p i j := p (ι i) (ι j)
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

def keep : Bank u A → Parent u r A :=
  Sum.map id (Sum.map id Sum.inr)

def diff (a : Request u) : (Parent u r A → ℝ) →ₗ[ℝ] ℝ where
  toFun p := (∑ i, ((a i).val : ℝ) * p (.inl i)) -
    ∑ k : Fin r, (2 : ℝ)^k.val * p (.inr (.inr (.inl k)))
  map_add' _ _ := by simp [mul_add, sum_add_distrib]; ring
  map_smul' c _ := by simp [mul_sub, mul_sum, mul_left_comm c]

def second (z : Vec u) : (Parent u r A → ℝ) →ₗ[ℝ] ℝ where
  toFun p := ∑ j, z j * p (.inr (.inl j))
  map_add' _ _ := by simp [mul_add, sum_add_distrib]
  map_smul' c _ := by simp [mul_sum, mul_left_comm c]

def score (a : Request u) (z : Vec u) : Point (Parent u r A) →ₗ[ℝ] ℝ where
  toFun p := diff a (fun i => (second (A := A) (r := r) z - diff (A := A) (r := r) a) (p i))
  map_add' p q := by
    simp only [Pi.add_apply, map_add]
    exact map_add (diff a) _ _
  map_smul' c p := by
    simp only [Pi.smul_apply, map_smul]
    exact map_smul (diff a) _ _

def wt (a : Request u) (x : Word (Fin u)) : ℕ :=
  ∑ i, if x i then (a i).val else 0
def num (b : Word (Fin r)) : ℕ := ∑ k, if b k then 2^k.val else 0
def gap (a : Request u) (w : Word (Parent u r A)) : ℝ :=
  (wt a (fun i => w (.inl i)) : ℝ) -
    (num (fun k => w (.inr (.inr (.inl k)))) : ℝ)
def test (z : Vec u) (w : Word (Parent u r A)) : ℝ :=
  ∑ j, z j * bit (w (.inr (.inl j)))

theorem value (a : Request u) (z : Vec u) (w : Word (Parent u r A)) :
    score a z (ver w) = gap a w * (test z w - gap a w) := by
  let v := bit ∘ w
  have hd : diff a v = gap a w := by
    simp [diff, gap, v, bit, wt, num, mul_ite]
  have he : (fun i => (second (A := A) (r := r) z - diff (A := A) (r := r) a) (ver w i)) =
      (test z w - gap a w) • v := by
    funext i
    change (second (A := A) (r := r) z - diff (A := A) (r := r) a) (v i • v) = (test z w - gap a w) * v i
    rw [map_smul, LinearMap.sub_apply, hd, smul_eq_mul, mul_comm]
    rfl
  change diff a (fun i => (second (A := A) (r := r) z - diff (A := A) (r := r) a) (ver w i)) = _
  rw [he, map_smul, hd, smul_eq_mul, mul_comm]

theorem winners (a : Request u) {z : Vec u} (hz : legal z)
    (w : Word (Parent u r A)) :
    score a z (ver w) ≤ 0 ∧ (score a z (ver w) = 0 ↔ gap a w = 0) := by
  have ht : |test z w| < 1 := by
    refine lt_of_le_of_lt ((abs_sum_le_sum_abs _ _).trans ?_) hz
    apply sum_le_sum
    intro j _
    unfold bit
    split <;> simp
  rw [abs_lt] at ht
  rw [value]
  by_cases hg : gap a w = 0
  · simp [hg]
  have one : 1 ≤ gap a w ∨ gap a w ≤ -1 := by
    unfold gap at hg ⊢
    generalize wt a _ = m, num _ = n at hg ⊢
    rcases lt_trichotomy m n with h | h | h
    · have h' : (m : ℝ) + 1 ≤ n := by exact_mod_cast h
      right; linarith
    · exact (hg (by simp [h])).elim
    · have h' : (n : ℝ) + 1 ≤ m := by exact_mod_cast h
      left; linarith
  have neg : gap a w * (test z w - gap a w) < 0 := by
    rcases one with h | h
    · exact mul_neg_of_pos_of_neg (by linarith) (by linarith)
    · exact mul_neg_of_neg_of_pos (by linarith) (by linarith)
  exact ⟨neg.le, iff_of_false neg.ne hg⟩

theorem extendWord (hu : 0 < u) (a : Request u) (x : Word (Bank u A)) :
    ∃ w : Word (Parent u (reg u) A), gap a w = 0 ∧ pull keep (ver w) = ver x := by
  let m := wt a (fun i => x (.inl i))
  have hm : m < 2^(reg u) := by
    haveI : NeZero u := ⟨hu.ne'⟩
    have h : m < ∑ _i : Fin u, u^4 := by
      apply sum_lt_sum_of_nonempty univ_nonempty
      intro i _
      split
      · exact (a i).isLt
      · exact Nat.pow_pos hu
    rw [sum_const, card_univ, Fintype.card_fin, smul_eq_mul,
        show u*u^4 = u^5 by ring] at h
    exact h.trans_le (Nat.le_pow_clog (by decide) _)
  obtain ⟨d, hd, he⟩ := SharedDigits.radix 2 (by decide) (reg u) m hm
  let b : Word (Fin (reg u)) := fun k => decide (d k = 1)
  have hb : num b = m := by
    unfold num
    apply Eq.trans _ he
    apply sum_congr rfl
    intro i _
    have : d i = 0 ∨ d i = 1 := by have := hd i; omega
    rcases this with h|h <;> simp [b, h]
  let w : Word (Parent u (reg u) A) := Sum.elim (fun i => x (.inl i))
    (Sum.elim (fun j => x (.inr (.inl j))) (Sum.elim b (fun t => x (.inr (.inr t)))))
  have hk (i : Bank u A) : w (keep i) = x i := by
    rcases i with i | j | t <;> rfl
  refine ⟨w, ?_, ?_⟩
  · change (m : ℝ) - (num b : ℝ) = 0
    rw [hb, sub_self]
  · funext i j
    change bit (w (keep i)) * bit (w (keep j)) = _
    rw [hk, hk]
    rfl

def probe (r : ℕ) (A : Type) (x y : Word (Fin u)) : Word (Parent u r A) :=
  Sum.elim x (Sum.elim y (fun _ => false))

def unit (i : Fin u) : Word (Fin u) := fun k => decide (k = i)
def blank : Word (Fin u) := fun _ => false

def rectangle (r : ℕ) (A : Type) (i j : Fin u) : Point (Parent u r A) :=
  ver (probe r A (unit i) (unit j)) - ver (probe r A (unit i) blank) -
    ver (probe r A blank (unit j)) + ver (probe r A (blank (u := u)) blank)

theorem mixed (a : Request u) (z : Vec u) (i j : Fin u) :
    score a z (rectangle r A i j) = outer a z i j := by
  simp [rectangle, map_sub, map_add, value, gap, test, num, wt, probe, unit,
    blank, bit, outer, mul_ite]
  ring

def hull (Q : Set (Point A)) := convexHull ℝ (Set.range ver + Q)
def face (s : Set (Point A)) (f : Point A →ₗ[ℝ] ℝ) (c : ℝ) :=
  {x | x ∈ s ∧ f x = c}

theorem hull_nonempty {Q : Set (Point A)} (h : Q.Nonempty) :
    (hull Q).Nonempty := by
  obtain ⟨q,hq⟩ := h
  let x : Word A := fun _ => false
  exact ⟨_, subset_convexHull ℝ _ (Set.mem_add.mpr
    ⟨ver x, ⟨x,rfl⟩, q, hq, rfl⟩)⟩

theorem face_hull (s : Set (Point A)) (f : Point A →ₗ[ℝ] ℝ) (c : ℝ)
    (le : ∀ x ∈ s, f x ≤ c) :
    (∀ x ∈ convexHull ℝ s, f x ≤ c) ∧
    face (convexHull ℝ s) f c = convexHull ℝ (face s f c) := by
  let good := {x | f x ≤ c ∧ (f x = c → x ∈ convexHull ℝ (face s f c))}
  have h : convexHull ℝ s ⊆ good := by
    apply convexHull_min
    · exact fun x hx => ⟨le x hx, fun he => subset_convexHull ℝ _ ⟨hx,he⟩⟩
    rw [convex_iff_forall_pos]
    rintro x ⟨hx,px⟩ y ⟨hy,py⟩ a b ha hb hab
    change f _ ≤ c ∧ (f _ = c → _)
    simp only [map_add, map_smul, smul_eq_mul]
    have eq : a*c + b*c = c := by rw [← add_mul, hab, one_mul]
    have ax := mul_le_mul_of_nonneg_left hx ha.le
    have by' := mul_le_mul_of_nonneg_left hy hb.le
    refine ⟨by linarith, fun hxy => ?_⟩
    have ex : f x = c := hx.eq_or_lt.resolve_right fun hlt => by
      linarith [mul_lt_mul_of_pos_left hlt ha]
    have ey : f y = c := hy.eq_or_lt.resolve_right fun hlt => by
      linarith [mul_lt_mul_of_pos_left hlt hb]
    exact convex_convexHull ℝ _ (px ex) (py ey) ha.le hb.le hab
  refine ⟨fun _ hx => (h hx).1, Set.Subset.antisymm (fun x hx => (h hx.1).2 hx.2) ?_⟩
  apply convexHull_min
  · exact fun _ hx => ⟨subset_convexHull ℝ _ hx.1, hx.2⟩
  rintro x ⟨hx,ex⟩ y ⟨hy,ey⟩ a b ha hb hab
  refine ⟨convex_convexHull ℝ _ hx hy ha hb hab, ?_⟩
  rw [map_add, map_smul, map_smul, ex, ey, smul_eq_mul, smul_eq_mul, ← add_mul, hab, one_mul]

/-- The projected summand keeps every maximizer of the old summand. -/
theorem restrict (hu : 0 < u) (a : Request u) {z : Vec u} (hz : legal z)
    (Q : Set (Point (Parent u (reg u) A))) (fin : Q.Finite) (ne : Q.Nonempty) :
    ∃ (c : ℝ) (Q' : Set (Point (Bank u A))), Q'.Finite ∧ Q'.Nonempty ∧
      (∀ x ∈ hull Q, score a z x ≤ c) ∧
      pull keep '' face (hull Q) (score a z) c = hull Q' := by
  classical
  let f := score (A := A) (r := reg u) a z
  let P : Point (Parent u (reg u) A) →ₗ[ℝ] Point (Bank u A) := pull keep
  obtain ⟨q, hq, best⟩ := exists_max_image fin.toFinset f (by
    obtain ⟨q,hq⟩ := ne
    exact ⟨q, fin.mem_toFinset.mpr hq⟩)
  have maxq (y) (hy : y ∈ Q) : f y ≤ f q := best y (fin.mem_toFinset.mpr hy)
  have sq : face Q f (f q) ⊆ Q := fun _ h => h.1
  have bound : ∀ x ∈ Set.range ver + Q, f x ≤ f q := by
    intro x hx
    obtain ⟨_,⟨w,rfl⟩,y,hy,rfl⟩ := Set.mem_add.mp hx
    rw [map_add]
    exact (add_le_add (winners a hz w).1 (maxq _ hy)).trans_eq (zero_add _)
  obtain ⟨le,he⟩ := face_hull _ f _ bound
  refine ⟨f q, P '' face Q f (f q), (fin.subset sq).image P,
    ⟨P q, q, ⟨fin.mem_toFinset.mp hq, rfl⟩, rfl⟩, le, ?_⟩
  change P '' face (convexHull ℝ (Set.range ver + Q)) f (f q) =
    convexHull ℝ (Set.range ver + P '' face Q f (f q))
  rw [he, LinearMap.image_convexHull]
  congr 1
  apply Set.Subset.antisymm
  · rintro _ ⟨x,⟨hx,hf⟩,rfl⟩
    obtain ⟨_,⟨w,rfl⟩,y,hy,rfl⟩ := Set.mem_add.mp hx
    rw [map_add] at hf ⊢
    have hw : f (ver w) ≤ 0 := (winners a hz w).1
    exact Set.mem_add.mpr ⟨_, ⟨w ∘ keep,rfl⟩, P y,
      ⟨y, ⟨hy, by linarith [maxq _ hy]⟩,rfl⟩, rfl⟩
  · intro x hx
    obtain ⟨_,⟨v,rfl⟩,_,⟨y,⟨hy,ey⟩,rfl⟩,rfl⟩ := Set.mem_add.mp hx
    obtain ⟨w, hw, ew⟩ := extendWord hu a v
    refine ⟨ver w + y, ⟨Set.mem_add.mpr ⟨_,⟨w,rfl⟩,_,hy,rfl⟩, ?_⟩, ?_⟩
    · have zw : f (ver w) = 0 := (winners a hz w).2.mpr hw
      rw [map_add, zw, ey, zero_add]
    · change P (ver w + y) = _
      change P (ver w) = _ at ew
      rw [map_add, ew]

#print axioms face_hull
#print axioms restrict
#print axioms value
#print axioms winners
#print axioms extendWord
#print axioms mixed
end
end SlqExposure
