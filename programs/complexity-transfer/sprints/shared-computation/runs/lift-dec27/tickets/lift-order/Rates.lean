import Columns

/-! Variable-rate first hits from sharp.md for reciprocal integer rates.
The set representation and pin encoding generalize Restriction.lean and
Pin.lean of lift-localize at 4b97a4a662721f65f5d7e658a887d7d958346c74.
All finite measures here are rational. -/
namespace OrderRates
open Finset Localize

abbrev Word (T : Type) := T → Bool
abbrev Cell (d : ℕ) := Bool × Option (Fin d)
abbrev Code (T : Type) (d : ℕ) := T → Cell d

variable {T : Type} [Fintype T] [DecidableEq T]
variable {d : ℕ}

def allows (p : Cell d) (b : Bool) : Prop := p.1 = b ∨ p.2 ≠ none

def compatible (J : Finset T) (ρ : Code T d) (x : Word T) : Prop :=
  ∀ i, if i ∈ J then allows (ρ i) (x i) else ρ i = (x i,none)

noncomputable def hit (d : ℕ) (J : Finset T) (A : Finset (Word T)) : Finset (Code T d) := by
  classical
  exact univ.filter fun ρ => ∃ x ∈ A, compatible J ρ x

lemma mem_hit {J : Finset T} {A : Finset (Word T)} {ρ : Code T d} :
    ρ ∈ hit d J A ↔ ∃ x ∈ A, compatible J ρ x := by
  classical
  simp [hit]

lemma copy_slice {J : Finset T} {i : T} (hi : i ∉ J) (A : Finset (Word T))
    (b : Bool) (p : Cell d) (ok : allows p b) :
    (hit d J (A.filter fun x => x i = b)).card ≤
      ((hit d (insert i J) A).filter fun ρ => ρ i = p).card := by
  have constant {ρ : Code T d} (h : ρ ∈ hit d J (A.filter fun x => x i = b)) :
      ρ i = (b,none) := by
    obtain ⟨x,hx,c⟩ := mem_hit.mp h
    simpa [hi,(mem_filter.mp hx).2] using c i
  apply card_le_card_of_injOn (fun ρ => Function.update ρ i p)
  · intro ρ h
    obtain ⟨x,hx,c⟩ := mem_hit.mp h
    obtain ⟨xa,xb⟩ := mem_filter.mp hx
    refine mem_filter.mpr ⟨mem_hit.mpr ⟨x,xa,?_⟩,by simp⟩
    intro j
    by_cases e : j = i
    · subst j
      simpa [xb] using ok
    · simpa [e] using c j
  · intro ρ hr σ hs eq
    funext j
    by_cases e : j = i
    · subst j
      exact (constant hr).trans (constant hs).symm
    · simpa [e] using congrFun eq j

lemma loss (d : ℕ) {u a : ℚ} (hu : 0 ≤ u) (le : u ≤ a) :
    a^(d+1) - u^(d+1) ≤ (d+1 : ℚ)*a^d*(a-u) := by
  induction d with
  | zero => simp
  | succ d ih =>
    have h := mul_le_mul_of_nonneg_left ih (hu.trans le)
    have j := mul_le_mul_of_nonneg_right (pow_le_pow_left₀ hu le (d+1)) (sub_nonneg.mpr le)
    push_cast
    rw [pow_succ a (d+1), pow_succ u (d+1)]
    simp only [pow_succ] at h j ⊢
    linarith only [h,j]

lemma combine (d : ℕ) {a b c : ℚ} (hb : 0 ≤ b) (le : b ≤ a)
    (hc : a + b + 2*d*a ≤ c) :
    (a^(d+1)+b^(d+1))*((2*(d+1 : ℚ))^(d+1)/2) ≤ c^(d+1) := by
  let u : ℚ := (a+b+2*d*a)/(2*(d+1))
  have ha := hb.trans le
  have nd : 0 ≤ (d : ℚ) := Nat.cast_nonneg _
  have hu : 0 ≤ u := by unfold u; exact div_nonneg (add_nonneg (add_nonneg ha hb) (mul_nonneg (mul_nonneg (by norm_num) nd) ha)) (by positivity)
  have eq : 2*(d+1 : ℚ)*u = a+b+2*d*a := by
    unfold u
    exact mul_div_cancel₀ _ (by positivity)
  have ua : u ≤ a := by
    apply le_of_mul_le_mul_left _ (show 0 < 2*(d+1 : ℚ) by positivity)
    linarith only [eq,le]
  have prod := mul_le_mul_of_nonneg_right (pow_le_pow_left₀ hb le d) hb
  have diff : (d+1 : ℚ)*a^d*(a-u) = a^d*(a-b)/2 := by
    linarith only [congrArg (fun x => x*a^d) eq]
  have hi := loss d hu ua
  rw [diff] at hi
  have half : (a^(d+1)+b^(d+1))/2 ≤ u^(d+1) := by
    rw [pow_succ a, pow_succ b]
    rw [pow_succ a] at hi
    linarith only [hi,prod]
  rw [← mul_div_assoc, mul_div_right_comm]
  apply le_trans (mul_le_mul_of_nonneg_right half (by positivity))
  rw [← mul_pow, mul_comm u, eq]
  exact pow_le_pow_left₀ (by positivity) hc _

set_option maxHeartbeats 800000 in
theorem expand (d : ℕ) (J : Finset T) (A : Finset (Word T)) :
    (A.card : ℚ) * ((2*(d+1 : ℚ))^(d+1)/2)^J.card ≤ ((hit d J A).card : ℚ)^(d+1) := by
  induction J using Finset.induction_on generalizing A with
  | empty =>
    have oneCopy : A.card ≤ (hit d ∅ A).card := by
      apply card_le_card_of_injOn (fun x i => (x i,none))
      · intro x hx
        exact mem_hit.mpr ⟨x,hx,by simp [compatible]⟩
      · intro x _ y _ eq
        funext i
        exact congrArg Prod.fst (congrFun eq i)
    rw [card_empty,pow_zero,mul_one]
    exact_mod_cast oneCopy.trans (Nat.le_self_pow (Nat.succ_ne_zero d) _)
  | @insert i J hi ih =>
    let D := fun b => A.filter fun x => x i = b
    let H := hit d (insert i J) A
    have split : A.card = (D true).card + (D false).card := by
      have hh := card_eq_sum_card_fiberwise (s := A) (f := fun x => x i)
        (t := univ) (fun _ _ => mem_univ _)
      rw [Fintype.sum_bool] at hh
      exact hh
    have pieces := card_eq_sum_card_fiberwise (s := H) (f := fun ρ => ρ i)
      (t := univ) (fun _ _ => mem_univ _)
    simp only [Fintype.sum_prod_type, Fintype.sum_bool, Fintype.sum_option] at pieces
    have bounds (b : Bool) :
        (hit d J (D true)).card + (hit d J (D false)).card + 2*d*(hit d J (D b)).card ≤
        H.card := by
      have tt := copy_slice hi A true (true,(none : Option (Fin d))) (.inl rfl)
      have ff := copy_slice hi A false (false,(none : Option (Fin d))) (.inl rfl)
      have extra (u : Bool) : d*(hit d J (D b)).card ≤
          ∑ j : Fin d, (H.filter fun ρ => ρ i = (u,some j)).card := by
        have hh := sum_le_sum (s := univ) fun (j : Fin d) _ =>
          copy_slice hi A b (u,some j) (.inr (by simp))
        simpa only [sum_const,card_univ,Fintype.card_fin,nsmul_eq_mul, Nat.cast_id] using hh
      have et := extra true
      have ef := extra false
      unfold H D at *
      linarith only [pieces,tt,ff,et,ef]
    let a : ℚ := (hit d J (D true)).card
    let b : ℚ := (hit d J (D false)).card
    have na : 0 ≤ a := Nat.cast_nonneg _
    have nb : 0 ≤ b := Nat.cast_nonneg _
    have h₁ : a + b + 2*d*a ≤ (H.card : ℚ) := by unfold a b; exact_mod_cast bounds true
    have h₂ : a + b + 2*d*b ≤ (H.card : ℚ) := by unfold a b; exact_mod_cast bounds false
    have sq : (a^(d+1)+b^(d+1))*((2*(d+1 : ℚ))^(d+1)/2) ≤ (H.card : ℚ)^(d+1) := by
      rcases le_total b a with le | le
      · exact combine d nb le h₁
      · rw [add_comm (a^(d+1))]
        exact combine d na le (by linarith only [h₂])
    rw [card_insert_of_not_mem hi,pow_succ _ J.card,split,Nat.cast_add,← mul_assoc,add_mul]
    refine le_trans ?_ sq
    have factor : (0 : ℚ) ≤ (2*(d+1 : ℚ))^(d+1)/2 :=
      div_nonneg (pow_nonneg (by positivity) _) (by norm_num)
    exact mul_le_mul_of_nonneg_right (add_le_add (ih (D true)) (ih (D false))) factor

theorem hitMass (d : ℕ) (A : Finset (Word T)) :
    mass A ≤ mass (hit d univ A)^(d+1) := by
  have eq : (Fintype.card (Code T d) : ℚ)^(d+1) =
      (Fintype.card (Word T) : ℚ) * ((2*(d+1 : ℚ))^(d+1)/2)^(Fintype.card T) := by
    simp only [Code, Word, Cell, Fintype.card_fun, Fintype.card_prod, Fintype.card_bool,
      Fintype.card_option, Fintype.card_fin, Nat.cast_pow, Nat.cast_mul, Nat.cast_add,
      Nat.cast_one, Nat.cast_ofNat]
    rw [← pow_mul, Nat.mul_comm, pow_mul, ← mul_pow]
    congr 1
    exact (mul_div_cancel₀ _ (by norm_num : (2 : ℚ) ≠ 0)).symm
  have pos : 0 < (Fintype.card (Word T) : ℚ) := by exact_mod_cast Fintype.card_pos
  have pos' : 0 < (Fintype.card (Code T d) : ℚ) := by exact_mod_cast Fintype.card_pos
  have card := expand d univ A
  rw [card_univ] at card
  unfold mass
  rw [← div_eq_mul_inv, ← div_eq_mul_inv, div_pow, div_le_div_iff₀ pos (pow_pos pos' (d+1)),
    eq, mul_left_comm, mul_comm ((↑(hit d univ A).card : ℚ)^(d+1))]
  exact mul_le_mul_of_nonneg_left card pos.le

def pin (J : Finset T) (x : Word T) (ρ : Code T d) : Code T d :=
  fun i => if i ∈ J then (x i,none) else ρ i

lemma pinMass (J : Finset T) (x : Word T) (H : Finset (Code T d)) :
    mass H ≤ mass (H.image (pin J x)) * (2*(d+1 : ℚ))^J.card := by
  let P := H.image (pin J x)
  let enc : ↥H → ↥P × (↥J → Cell d) :=
    fun ρ => (⟨_,mem_image_of_mem (pin J x) ρ.property⟩,fun i => ρ.val i)
  have inj : Function.Injective enc := by
    intro ρ σ eq
    apply Subtype.ext
    funext i
    by_cases hp : i ∈ J
    · exact congrFun (congrArg Prod.snd eq) ⟨i,hp⟩
    · have hh : pin J x ρ.val = pin J x σ.val := congrArg Subtype.val (congrArg Prod.fst eq)
      simpa [pin,hp] using congrFun hh i
  have hc := Fintype.card_le_of_injective enc inj
  rw [Fintype.card_prod,Fintype.card_coe,Fintype.card_coe,Fintype.card_fun,Fintype.card_coe] at hc
  simp only [Cell,Fintype.card_prod,Fintype.card_bool,Fintype.card_option,Fintype.card_fin] at hc
  unfold mass
  rw [mul_right_comm]
  apply mul_le_mul_of_nonneg_right _ (inv_nonneg.mpr (Nat.cast_nonneg _))
  exact_mod_cast hc

variable {s t : ℕ}

lemma pinsDisjoint (d : ℕ) (C : Fin s → Finset (Word T)) (J : Fin s → Finset T)
    (x : Fin s → Word T)
    (spec : ∀ i y, y ∈ C i ↔ ∀ j ∈ J i, y j = x i j) :
    (↑(univ : Finset (Fin s)) : Set (Fin s)).PairwiseDisjoint
      (fun i => (hit d univ (first C i)).image (pin (J i) (x i))) := by
  let P := fun i => (hit d univ (first C i)).image (pin (J i) (x i))
  have ext (i) (ρ) (hp : ρ ∈ P i) :
      ∃ y ∈ first C i, ∀ j, allows (ρ j) (y j) := by
    obtain ⟨σ,hs,rfl⟩ := mem_image.mp hp
    obtain ⟨y,hy,c⟩ := mem_hit.mp hs
    refine ⟨y,hy,?_⟩
    intro j
    by_cases h : j ∈ J i
    · have eq := (spec i y).mp (mem_filter.mp hy).1 j h
      exact Or.inl (by simpa [pin,h] using eq.symm)
    · simpa [pin,h] using c j
  have order (i j) (ρ) (hi : ρ ∈ P i) (hj : ρ ∈ P j) : i ≤ j := by
    obtain ⟨y,hy,c⟩ := ext i ρ hi
    apply (mem_filter.mp hy).2
    apply (spec j y).mpr
    intro k hk
    obtain ⟨σ,_,eq⟩ := mem_image.mp hj
    have test := c k
    rw [← eq] at test
    have answer : x j k = y k := by simpa [allows,pin,hk] using test
    exact answer.symm
  intro i _ j _ ne
  exact disjoint_left.mpr (fun {ρ} hi hj => ne (le_antisymm (order i j ρ hi hj) (order j i ρ hj hi)))


/-- The union bound with restriction probability 1/(d+1), including
arbitrary overlapping cylinders and decreasing surrounding domains. -/
theorem deletion (d : ℕ) (C V : Fin s → Finset (Word T)) (J : Fin s → Finset T)
    (x : Fin s → Word T) (width : ∀ i, (J i).card ≤ t)
    (spec : ∀ i y, y ∈ C i ↔ ∀ j ∈ J i, y j = x i j)
    (ordered : ∀ i j, i ≤ j → V j ⊆ V i)
    {h : ℚ} (hh : 0 ≤ h) (tiny : ∀ i, mass (V i ∩ C i) ≤ h^(d+1)) :
    mass (univ.biUnion fun i => V i ∩ C i) ≤ (2*(d+1 : ℚ))^t * h^d := by
  classical
  let H := fun i => hit d univ (first C i)
  let P := fun i => (H i).image (pin (J i) (x i))
  have disj : (↑(univ : Finset (Fin s)) : Set (Fin s)).PairwiseDisjoint P :=
    pinsDisjoint d C J x spec
  have packed : ∑ i, mass (P i) ≤ 1 := by
    have eq : ∑ i, mass (P i) = mass (univ.biUnion P) := by
      unfold mass
      rw [card_biUnion disj,Nat.cast_sum,sum_mul]
    rw [eq]
    exact (mono (subset_univ _)).trans_eq one
  have cap : ∑ i, mass (H i) ≤ (2*(d+1 : ℚ))^t := by
    calc
      _ ≤ ∑ i, mass (P i) * (2*(d+1 : ℚ))^t := by
        apply sum_le_sum
        intro i _
        have base : (1 : ℚ) ≤ 2*(d+1 : ℚ) := by linarith [Nat.cast_nonneg (α := ℚ) d]
        exact (pinMass (J i) (x i) (H i)).trans (mul_le_mul_of_nonneg_left
          (pow_le_pow_right₀ base (width i)) (nonneg _))
      _ ≤ _ := by
        rw [← sum_mul]
        exact mul_le_of_le_one_left (by positivity) packed
  have sub : (univ.biUnion fun i => V i ∩ C i) ⊆
      (univ.biUnion fun i => V i ∩ first C i) := by
    intro y hy
    obtain ⟨j, _, hj⟩ := mem_biUnion.mp hy
    obtain ⟨yV,yC⟩ := mem_inter.mp hj
    let M := univ.filter fun i => y ∈ C i
    have mj : j ∈ M := mem_filter.mpr ⟨mem_univ _,yC⟩
    let i := M.min' ⟨j,mj⟩
    refine mem_biUnion.mpr ⟨i,mem_univ _,mem_inter.mpr ⟨ordered i j (min'_le _ _ mj) yV,?_⟩⟩
    exact mem_filter.mpr ⟨(mem_filter.mp (min'_mem M ⟨j,mj⟩)).2,
      fun a ha => min'_le M a (mem_filter.mpr ⟨mem_univ _,ha⟩)⟩
  apply (mono sub).trans
  apply (many _).trans
  apply le_trans _ (mul_le_mul_of_nonneg_right cap (pow_nonneg hh d))
  rw [sum_mul]
  apply sum_le_sum
  intro i _
  have h₁ : mass (V i ∩ first C i) ≤ mass (first C i) := mono inter_subset_right
  have h₂ : mass (V i ∩ first C i) ≤ h^(d+1) := by
    refine (mono ?_).trans (tiny i)
    intro y hy
    exact mem_inter.mpr ⟨(mem_inter.mp hy).1, (mem_filter.mp (mem_inter.mp hy).2).1⟩
  apply le_of_pow_le_pow_left₀ (Nat.succ_ne_zero d) (mul_nonneg (nonneg _) (pow_nonneg hh d))
  rw [mul_pow, pow_succ (mass (V i ∩ first C i)), mul_comm (mass (V i ∩ first C i) ^ d), ← pow_mul,
    Nat.mul_comm d (d+1), pow_mul]
  exact mul_le_mul (h₁.trans (hitMass d (first C i)))
    (pow_le_pow_left₀ (nonneg _) h₂ d) (pow_nonneg (nonneg _) _) (pow_nonneg (nonneg _) _)

#print axioms OrderRates.deletion
end OrderRates
