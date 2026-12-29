import Hit
import Mathlib.Data.Finset.Option
import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Fintype.BigOperators

namespace FieldSelection
open Finset

def phi (w t : ℕ) : ℕ := 2^(w+1-t)*(t*t + 3*t + 4)

theorem telescope {w t : ℕ} (le : t ≤ w) :
    phi w (t+1) + 2^(w-t)*t*(t+1) = phi w t := by
  unfold phi
  rw [show w+1-t = w-t+1 by omega, show w+1-(t+1) = w-t by omega, pow_succ]
  ring

-- The finite hit estimate, including the floor loss at each size.
theorem fee {I V : Type} [DecidableEq V] [Fintype V]
    (R : Finset I) (opts : I → Finset V) (w t : ℕ) (size : Fintype.card V = 2^w)
    (ok : ∀ i ∈ R, (opts i).card = 2^t) (le : t ≤ w) :
    ∃ (H : Finset V) (E : Finset I), E ⊆ R ∧ (∀ i ∈ R, i ∉ E → ∃ x ∈ H, x ∈ opts i) ∧
      (H.card + E.card)*w + R.card*t + phi w (t+1) ≤ R.card*w + w + phi w t := by
  classical
  have pos : 0 < 2^w := Nat.pow_pos (by decide)
  have U : (univ : Finset V).Nonempty := card_pos.mp (by rw [card_univ, size]; exact pos)
  have tel := telescope le
  by_cases endpt : t = w
  · obtain ⟨v,hv⟩ := U
    refine ⟨{v},∅, empty_subset _, ?_, ?_⟩
    · intro i hi _
      have h : opts i = univ := eq_of_subset_of_card_le (subset_univ _) (by
        rw [ok i hi, card_univ, size, endpt])
      exact ⟨v, mem_singleton_self _, h.symm ▸ hv⟩
    · rw [card_empty, card_singleton, Nat.add_zero, Nat.one_mul, endpt]
      subst t
      omega
  let b := 2^(w-t)*t / (w-t) + 1
  have den : 0 < w-t := by omega
  have exp : 2^(w-t)*2^t = 2^w := by rw [← pow_add, Nat.sub_add_cancel le]
  have ample : 2^(w-t)*t ≤ b * (w-t) := (Nat.lt_mul_div_succ _ den).le.trans
    (le_of_eq (Nat.mul_comm _ _))
  have cheap : b*w ≤ w + 2^(w-t)*t*(t+1) := by
    have small : w ≤ (w-t)*(t+1) := by
      rw [Nat.mul_add, Nat.mul_one]
      have h := Nat.mul_le_mul_right t den
      rw [Nat.one_mul] at h
      omega
    dsimp only [b]
    rw [Nat.add_mul, Nat.one_mul, Nat.add_comm]
    exact Nat.add_le_add_left (calc
      _ ≤ _ := Nat.mul_le_mul_left _ small
      _ ≤ _ := by rw [← mul_assoc]; exact Nat.mul_le_mul_right _ (Nat.div_mul_le_self _ _)) _
  obtain ⟨H,E,_,hb,sub,hit,cost⟩ := AddressHit.greedy univ U R opts (2^t)
    (fun i hi => ⟨subset_univ _, (ok i hi).ge⟩) b
  rw [card_univ, size] at cost
  have goal : E.card*w ≤ R.card*(w-t) := by
    apply Nat.le_of_mul_le_mul_right _ pos
    have sum : w*2^w ≤ (2^w+b*2^t)*(w-t) := by
      calc
        _ = 2^w*(w-t) + (2^(w-t)*t)*2^t := by
          rw [mul_right_comm (2^(w-t)) t, exp, ← Nat.mul_add, Nat.sub_add_cancel le, mul_comm]
        _ ≤ 2^w*(w-t) + (b*(w-t))*2^t := Nat.add_le_add_left (Nat.mul_le_mul_right _ ample) _
        _ = _ := by ring
    calc
      _ = E.card*(w*2^w) := by ring
      _ ≤ _ := Nat.mul_le_mul_left _ sum
      _ = E.card*(2^w+b*2^t)*(w-t) := by ring
      _ ≤ _ := Nat.mul_le_mul_right _ cost
      _ = _ := by ring
  refine ⟨H,E,sub,hit,?_⟩
  have pay := (Nat.mul_le_mul_right w hb).trans cheap
  have e := Nat.add_le_add_right goal (R.card*t)
  rw [← Nat.mul_add, Nat.sub_add_cancel le] at e
  rw [add_mul]
  omega

variable {I D V : Type} [DecidableEq I] [DecidableEq D] [DecidableEq V]

-- Take a maximal disjoint family of maximum-size supports. No digit in
-- any of its supports can remain free at another stage.
omit [DecidableEq V] in
theorem batch (R : Finset I) (p : I → Finset D) (t : ℕ)
    (lim : ∀ i ∈ R, (p i).card ≤ t) :
    ∃ B ⊆ R, (∀ i ∈ B, (p i).card = t) ∧
      (B : Set I).PairwiseDisjoint p ∧
      ∀ i ∈ R \ B, (p i \ B.biUnion p).card < t := by
  classical
  let ok := fun B : Finset I =>
    (∀ i ∈ B, (p i).card = t) ∧ (B : Set I).PairwiseDisjoint p
  let good := R.powerset.filter ok
  have ne : good.Nonempty :=
    ⟨∅, mem_filter.mpr ⟨mem_powerset.mpr (empty_subset _), by simp [ok]⟩⟩
  obtain ⟨B,hB,big⟩ := exists_max_image good card ne
  obtain ⟨sub,h,dis⟩ := mem_filter.mp hB
  have inside := mem_powerset.mp sub
  refine ⟨B,inside,h,dis,?_⟩
  intro i hi
  obtain ⟨ir,ib⟩ := mem_sdiff.mp hi
  by_contra! bad
  have same : (p i).card = t :=
    Nat.le_antisymm (lim i ir) (bad.trans (card_le_card sdiff_subset))
  have free := AddressHit.tied (B.biUnion p) (p i) t (lim i ir) bad
  have sep : ∀ j ∈ B, Disjoint (p i) (p j) :=
    fun j hj => free.mono_right (subset_biUnion_of_mem p hj)
  have bigger : insert i B ∈ good := by
    refine mem_filter.mpr ⟨mem_powerset.mpr (insert_subset ir inside), ?_, ?_⟩
    · intro j hj
      rcases mem_insert.mp hj with rfl|hmem
      · exact same
      · exact h j hmem
    · intro a ha b hb diff
      rcases mem_insert.mp ha with rfl|aa <;> rcases mem_insert.mp hb with rfl|bb
      · exact (diff rfl).elim
      · exact sep _ bb
      · exact (sep _ aa).symm
      · exact dis aa bb diff
  have impossible := big _ bigger
  rw [card_insert_of_not_mem ib] at impossible
  omega

def patch (x : D → Bool) (u : Finset D) (a : ↥u → Bool) : D → Bool :=
  fun j => if h : j ∈ u then a ⟨j,h⟩ else x j

def val (f : I → (D → Bool) → V) (x : D → Bool) (r : Finset I) : Finset V :=
  r.image (fun i => f i x)

-- An address is a function whose set of occurring variables is exact:
-- equality of the words is equivalent to agreement on those variables.
def faithful (f : I → (D → Bool) → V) (supp : I → Finset D) :=
  ∀ (i : I) (x y : D → Bool), f i x = f i y ↔ ∀ j ∈ supp i, x j = y j

omit [DecidableEq I] [DecidableEq V] in
theorem options (f : I → (D → Bool) → V) (supp : I → Finset D)
    (exactly : faithful f supp) (i : I) (x : D → Bool) (u : Finset D)
    (sub : u ⊆ supp i) :
    Function.Injective (fun a : ↥u → Bool => f i (patch x u a)) := by
  intro a b eq
  funext j
  have same := (exactly i _ _).mp eq j (sub j.property)
  simpa [patch, j.property] using same

variable [Fintype V]

omit [DecidableEq I] in
theorem combine (B : Finset I) (U : Finset D) (supp : I → Finset D)
    (p : I → Finset D) (parts : ∀ i, p i = supp i ∩ U) (f : I → (D → Bool) → V)
    (exactly : faithful f supp) (x : D → Bool) (w t : ℕ)
    (size : Fintype.card V = 2^w) (le : t ≤ w)
    (cards : ∀ i ∈ B, (p i).card = t) (sep : (B : Set I).PairwiseDisjoint p) :
    ∃ y, (∀ d, d ∉ B.biUnion p → y d = x d) ∧
      (val f y B).card*w + B.card*t + phi w (t+1) ≤ B.card*w + w + phi w t := by
  classical
  let opt := fun i => (univ : Finset (↥(p i) → Bool)).image
      (fun a => f i (patch x (p i) a))
  have num : ∀ i ∈ B, (opt i).card = 2^t := by
    intro i hi
    have sub : p i ⊆ supp i := by rw [parts]; exact inter_subset_left
    dsimp only [opt]
    rw [card_image_of_injective _ (options f supp exactly i x _ sub), card_univ,
        Fintype.card_fun, Fintype.card_bool, Fintype.card_coe, cards i hi]
  obtain ⟨H,E,_,hit,cost⟩ := fee B opt w t size num le
  have choices : ∀ i, ∃ a : ↥(p i) → Bool, i ∈ B → i ∉ E → f i (patch x (p i) a) ∈ H := by
    intro i
    by_cases good : i ∈ B ∧ i ∉ E
    · obtain ⟨v,hv,ok⟩ := hit _ good.1 good.2
      obtain ⟨a,_,rfl⟩ := mem_image.mp ok
      exact ⟨a,fun _ _ => hv⟩
    · exact ⟨fun _ => false, fun h e => (good ⟨h,e⟩).elim⟩
  choose a legal using choices
  let belonged := fun j i => i ∈ B ∧ j ∈ p i
  let y := fun j => if h : ∃ i, belonged j i then
      a h.choose ⟨j,h.choose_spec.2⟩ else x j
  have outside : ∀ d, d ∉ B.biUnion p → y d = x d := by
    intro d hd
    have no : ¬∃ i, belonged d i := fun h => hd (mem_biUnion.mpr h)
    exact dif_neg no
  have agrees : ∀ i ∈ B, f i y = f i (patch x (p i) (a i)) := by
    intro i hi
    apply (exactly i _ _).mpr
    intro j hj
    by_cases inP : j ∈ p i
    · have ex : ∃ u, belonged j u := ⟨i,hi,inP⟩
      have uniq : ex.choose = i := by
        by_contra ne
        exact disjoint_left.mp (sep ex.choose_spec.1 hi ne) ex.choose_spec.2 inP
      dsimp only [y, patch]
      rw [dif_pos ex, dif_pos inP]
      congr 1
      all_goals subst i; rfl
    · have unused : j ∉ B.biUnion p := by
        intro h
        obtain ⟨l,_,hl⟩ := mem_biUnion.mp h
        rw [parts] at hl
        exact inP ((parts i).symm ▸ mem_inter.mpr ⟨hj,(mem_inter.mp hl).2⟩)
      rw [outside j unused]
      simp [patch, inP]
  have sub : val f y B ⊆ H ∪ val f y E := by
    intro b hb
    obtain ⟨i,hi,rfl⟩ := mem_image.mp hb
    by_cases e : i ∈ E
    · exact mem_union_right _ (mem_image_of_mem _ e)
    · exact mem_union_left _ ((agrees i hi).symm ▸ legal i hi e)
  have count : (val f y B).card ≤ H.card + E.card :=
    (card_le_card sub).trans ((card_union_le _ _).trans (Nat.add_le_add_left card_image_le _))
  exact ⟨y, outside, (Nat.add_le_add_right (Nat.add_le_add_right
    (Nat.mul_le_mul_right w count) _) _).trans cost⟩

-- Induct on the maximum number of free digits in any remaining field.
-- The smaller call may change only digits outside the completed batch.
theorem concentrate (f : I → (D → Bool) → V) (supp : I → Finset D)
    (exactly : faithful f supp) (w : ℕ) (size : Fintype.card V = 2^w)
    (h : ℕ) (le : h ≤ w) (R : Finset I) (U : Finset D) (x : D → Bool)
    (cover : U ⊆ R.biUnion supp)
    (lim : ∀ i ∈ R, (supp i ∩ U).card ≤ h) :
    ∃ y, (∀ d, d ∉ U → y d = x d) ∧
      (val f y R).card*w + U.card + phi w (h+1) ≤ R.card*w + h*w + phi w 1 := by
  induction h generalizing R U x with
  | zero =>
    have empty : U = ∅ := by
      apply eq_empty_iff_forall_not_mem.mpr
      intro d hd
      obtain ⟨i,hi,hs⟩ := mem_biUnion.mp (cover hd)
      exact (Nat.not_lt.mpr (lim i hi)) (card_pos.mpr ⟨d,mem_inter.mpr ⟨hs,hd⟩⟩)
    refine ⟨x,fun _ _ => rfl, ?_⟩
    rw [empty, card_empty, add_zero, zero_mul, add_zero]
    exact Nat.add_le_add_right (Nat.mul_le_mul_right _ card_image_le) _
  | succ h ih =>
    let p := fun i => supp i ∩ U
    obtain ⟨B,sub,cards,sep,maximal⟩ := batch R p (h+1) lim
    let A := B.biUnion p
    have au : A ⊆ U := by
      intro j hj
      obtain ⟨i,_,hi⟩ := mem_biUnion.mp hj
      exact (mem_inter.mp hi).2
    have count : A.card = B.card*(h+1) := by
      dsimp only [A]
      rw [card_biUnion sep, sum_congr rfl cards]
      simp
    obtain ⟨z,out,cost⟩ := combine B U supp p (fun _ => rfl) f exactly x w (h+1)
      size le cards sep
    have remain : U \ A ⊆ (R \ B).biUnion supp := by
      intro j hj
      obtain ⟨ju,ja⟩ := mem_sdiff.mp hj
      obtain ⟨i,hi,hs⟩ := mem_biUnion.mp (cover ju)
      have ib : i ∉ B := fun hb => ja (mem_biUnion.mpr ⟨i,hb,mem_inter.mpr ⟨hs,ju⟩⟩)
      exact mem_biUnion.mpr ⟨i,mem_sdiff.mpr ⟨hi,ib⟩,hs⟩
    have next : ∀ i ∈ R \ B, (supp i ∩ (U \ A)).card ≤ h := by
      intro i hi
      have set : supp i ∩ (U \ A) ⊆ p i \ A := by
        intro d hd
        obtain ⟨s,m⟩ := mem_inter.mp hd
        obtain ⟨a,b⟩ := mem_sdiff.mp m
        exact mem_sdiff.mpr ⟨mem_inter.mpr ⟨s,a⟩,b⟩
      exact (card_le_card set).trans (Nat.le_of_lt_succ (maximal i hi))
    obtain ⟨y,stay,less⟩ := ih (by omega) (R \ B) (U \ A) z remain next
    have fixed : ∀ i ∈ B, f i y = f i z := by
      intro i hi
      apply (exactly i _ _).mpr
      intro j hj
      apply stay
      intro moved
      obtain ⟨hu,ha⟩ := mem_sdiff.mp moved
      exact ha (mem_biUnion.mpr ⟨i,hi,mem_inter.mpr ⟨hj,hu⟩⟩)
    have subset : val f y R ⊆ val f y (R \ B) ∪ val f z B := by
      intro b hb
      obtain ⟨i,hi,rfl⟩ := mem_image.mp hb
      by_cases e : i ∈ B
      · exact mem_union_right _ (mem_image.mpr ⟨i,e,(fixed i e).symm⟩)
      · exact mem_union_left _ (mem_image_of_mem _ (mem_sdiff.mpr ⟨hi,e⟩))
    have total := Nat.mul_le_mul_right w ((card_le_card subset).trans (card_union_le _ _))
    refine ⟨y,?_,?_⟩
    · intro d hd
      exact (stay _ (fun hj => hd (sdiff_subset hj))).trans (out _ (fun hj => hd (au hj)))
    · have pieces := card_sdiff_add_card_eq_card au
      have rows := congrArg (fun n => n*w) (card_sdiff_add_card_eq_card sub)
      dsimp only at rows
      rw [Nat.add_mul] at rows total
      rw [Nat.succ_mul]
      omega

theorem limit (R : Finset I) (f : I → (D → Bool) → V) (supp : I → Finset D)
    (exactly : faithful f supp) (w : ℕ) (size : Fintype.card V = 2^w)
    (width : ∀ i ∈ R, (supp i).card ≤ w) :
    ∃ y, (val f y R).card*w + (R.biUnion supp).card ≤ R.card*w + 8*2^w + w*w := by
  obtain ⟨y,_,bound⟩ := concentrate f supp exactly w size w le_rfl R (R.biUnion supp)
    (fun _ => false) Subset.rfl (fun i hi => (card_le_card inter_subset_left).trans (width i hi))
  have init : phi w 1 = 8*2^w := by
    unfold phi
    rw [Nat.add_sub_cancel]
    ring
  rw [init] at bound
  exact ⟨y, by omega⟩

variable {w : ℕ}

def bits (wire : I → Fin w → Option D) (sign : I → Fin w → Bool)
    (i : I) (x : D → Bool) (j : Fin w) : Bool :=
  (match wire i j with
   | none => false
   | some d => x d) ^^ sign i j

def occurring (wire : I → Fin w → Option D) (i : I) : Finset D :=
  eraseNone (univ.image (wire i))

omit [DecidableEq I] in
theorem exactBits (wire : I → Fin w → Option D) (sign : I → Fin w → Bool) :
    faithful (bits wire sign) (occurring wire) := by
  intro i x y
  constructor
  · intro eq d hd
    obtain ⟨j,_,e⟩ := mem_image.mp (mem_eraseNone.mp hd)
    have point := congrFun eq j
    simp only [bits, e] at point
    cases h : sign i j <;> simpa [h] using point
  · intro agreement
    funext j
    cases e : wire i j with
    | none => simp [bits, e]
    | some d =>
      have hd : d ∈ occurring wire i :=
        mem_eraseNone.mpr (mem_image.mpr ⟨j,mem_univ _,e⟩)
      simp [bits, e, agreement d hd]

-- The final statement has no support hypothesis. A none slot is the
-- constant sign; a some slot is a copy with that sign.
theorem printed (R : Finset I) (wire : I → Fin w → Option D)
    (sign : I → Fin w → Bool) :
    ∃ x : D → Bool,
      (R.image (fun i => bits wire sign i x)).card*w + (R.biUnion (occurring wire)).card
        ≤ R.card*w + 8*2^w + w*w := by
  refine limit R _ _ (exactBits wire sign) w ?_ ?_
  · rw [Fintype.card_fun, Fintype.card_bool, Fintype.card_fin]
  · intro i _
    calc
      _ ≤ (univ.image (wire i)).card :=
        card_le_card_of_injOn some (fun _ hd => mem_eraseNone.mp hd)
          (fun _ _ _ _ e => Option.some.inj e)
      _ ≤ (univ : Finset (Fin w)).card := card_image_le
      _ = w := by simp

#print axioms telescope
#print axioms fee
#print axioms batch
#print axioms options
#print axioms combine
#print axioms concentrate
#print axioms limit
#print axioms exactBits
#print axioms printed
end FieldSelection
