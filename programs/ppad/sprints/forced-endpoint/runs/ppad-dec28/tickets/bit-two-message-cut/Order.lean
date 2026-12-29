import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Max
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Ring

/- The mask lists the coordinates that will actually be compared,
   in their original relative order. The replier can put these first
   and force all others unequal by a reserved letter. -/
namespace OrderCut

open Finset
open scoped BigOperators
abbrev Word (X : Type) (p : ℕ) := Fin p → X

variable {X : Type} {p : ℕ}

def put (x : X) (u : Word X p) : Word X (p+1) := Fin.cons x u

@[simp] lemma put_zero (x : X) (u : Word X p) : put x u 0 = x := rfl
@[simp] lemma put_succ (x : X) (u : Word X p) (i : Fin p) :
    put x u i.succ = u i := by simp [put]

lemma put_inj (x : X) : Function.Injective (@put X p x) := by
  intro u v e
  funext i
  simpa using congrFun e i.succ

def avoid (u y z : Word X p) (m : Word Bool p) :=
  ∀ j, m j = true → u j ≠ y j ∧ u j ≠ z j

/-- Equality at exactly the first t selected coordinates. -/
def agrees : {k : ℕ} → Word X k → Word X k → Word Bool k → ℕ → Prop
  | 0, _, _, _, t => t = 0
  | _+1, x, y, m, t =>
    if m 0 then
      (x 0 = y 0 ∧ ∃ r, t = r+1 ∧ agrees (Fin.tail x) (Fin.tail y) (Fin.tail m) r) ∨
      (x 0 ≠ y 0 ∧ t = 0 ∧ avoid (Fin.tail x) (Fin.tail y) (Fin.tail y) (Fin.tail m))
    else agrees (Fin.tail x) (Fin.tail y) (Fin.tail m) t

@[simp] lemma tail_put (x : X) (u : Word X p) : Fin.tail (put x u) = u :=
  funext fun i => put_succ x u i

lemma agree_none {u y z : Word X p} {m : Word Bool p} (h : avoid u y z m) :
    agrees u y m 0 := by
  induction p with
  | zero => rfl
  | succ p ih =>
    have d : avoid (Fin.tail u) (Fin.tail y) (Fin.tail z) (Fin.tail m) :=
      fun j => h j.succ
    rw [agrees]
    split
    · rename_i e
      exact Or.inr ⟨(h 0 e).1, rfl, fun j hj => ⟨(d j hj).1,(d j hj).1⟩⟩
    · exact ih d

lemma front {u v : Word X p} {m : Word Bool p} {t : ℕ} (b : Bool) (x : X)
    (h : agrees u v m t) : agrees (put x u) (put x v) (put b m) (t+b.toNat) := by
  cases b <;> simp [agrees, h]

structure Good (C : Finset (Word X p)) (m : Word Bool p) (D : Finset (Word X p)) : Prop where
  sub : D ⊆ C
  free : D.Nonempty → ∀ y z, ∃ u ∈ C, avoid u y z m
  sep : ∀ y ∈ D, ∀ z ∈ D, y ≠ z →
    ∃ u ∈ C, ∃ t, agrees u y m (t+1) ∧ agrees u z m t

variable [Fintype X] [DecidableEq X]

def fibre (C : Finset (Word X (p+1))) (x : X) : Finset (Word X p) :=
  univ.filter fun u => put x u ∈ C

@[simp] lemma mem_fibre {C : Finset (Word X (p+1))} {x : X} {u : Word X p} :
    u ∈ fibre C x ↔ put x u ∈ C := by simp [fibre]

def pack (D : X → Finset (Word X p)) : Finset (Word X (p+1)) :=
  univ.biUnion fun x => (D x).image (put x)

lemma mem_pack {D : X → Finset (Word X p)} {w} :
    w ∈ pack D ↔ ∃ x, ∃ u ∈ D x, put x u = w := by simp [pack]

lemma size_pack (D : X → Finset (Word X p)) :
    (pack D).card = ∑ x, (D x).card := by
  unfold pack
  rw [card_biUnion]
  · simp [card_image_of_injective _ (put_inj _)]
  · intro x _ y _ h
    apply disjoint_left.mpr
    intro v hx hy
    obtain ⟨u,_,rfl⟩ := mem_image.mp hx
    obtain ⟨w,_,e⟩ := mem_image.mp hy
    exact h (congrFun e.symm 0)

lemma rebuild (C : Finset (Word X (p+1))) : pack (fibre C) = C := by
  ext w
  rw [mem_pack]
  constructor
  · rintro ⟨x,u,h,rfl⟩
    exact mem_fibre.mp h
  · intro hw
    have e : put (w 0) (Fin.tail w) = w := by
      funext i
      cases i using Fin.cases <;> simp [Fin.tail]
    exact ⟨w 0, Fin.tail w, mem_fibre.mpr (e.symm ▸ hw), e⟩

lemma keepOne {C : Finset (Word X (p+1))} {x : X} {D : Finset (Word X p)}
    {m : Word Bool p} (g : Good (fibre C x) m D) :
    Good C (put false m) (D.image (put x)) := by
  constructor
  · intro v hv
    obtain ⟨u,h,rfl⟩ := mem_image.mp hv
    exact mem_fibre.mp (g.sub h)
  · intro h y z
    obtain ⟨u,hu,d⟩ := g.free (image_nonempty.mp h) (Fin.tail y) (Fin.tail z)
    refine ⟨put x u,mem_fibre.mp hu,?_⟩
    intro i e
    cases i using Fin.cases with
    | zero => simp at e
    | succ j => simpa [Fin.tail] using d j (by simpa using e)
  · intro y hy z hz ne
    obtain ⟨v,hv,rfl⟩ := mem_image.mp hy
    obtain ⟨w,hw,rfl⟩ := mem_image.mp hz
    obtain ⟨u,hu,t,l,r⟩ := g.sep _ hv _ hw (fun e => ne (congrArg (put x) e))
    exact ⟨_,mem_fibre.mp hu,t,front false x l,front false x r⟩

lemma join {C : Finset (Word X (p+1))} {D : X → Finset (Word X p)}
    {m : Word Bool p} (g : ∀ x, Good (fibre C x) m (D x))
    (many : 2 < (univ.filter fun x => (D x).Nonempty).card) :
    Good C (put true m) (pack D) := by
  constructor
  · intro w hw
    obtain ⟨x,u,h,rfl⟩ := mem_pack.mp hw
    exact mem_fibre.mp ((g x).sub h)
  · intro _ y z
    have outside : ¬(univ.filter fun x => (D x).Nonempty) ⊆ {y 0,z 0} := by
      intro sub
      have e := (card_le_card sub).trans (card_insert_le _ _)
      simp only [card_singleton] at e
      omega
    obtain ⟨x,hx,h⟩ := not_subset.mp outside
    simp at h
    obtain ⟨u,hu,d⟩ := (g x).free (mem_filter.mp hx).2 (Fin.tail y) (Fin.tail z)
    refine ⟨put x u,mem_fibre.mp hu,?_⟩
    intro i e
    cases i using Fin.cases with
    | zero => exact h
    | succ j => simpa [Fin.tail] using d j (by simpa using e)
  · intro y hy z hz ne
    obtain ⟨x,v,hv,rfl⟩ := mem_pack.mp hy
    obtain ⟨w,r,hr,rfl⟩ := mem_pack.mp hz
    by_cases e : x = w
    · subst w
      obtain ⟨u,hu,t,l,h⟩ := (g x).sep _ hv _ hr (fun e => ne (congrArg (put x) e))
      exact ⟨_,mem_fibre.mp hu,t+1,front true x l,front true x h⟩
    · obtain ⟨u,hu,d⟩ := (g x).free ⟨_,hv⟩ v r
      refine ⟨_,mem_fibre.mp hu,0,front true x (agree_none d),?_⟩
      rw [agrees]
      simp only [put_zero, tail_put, if_true]
      exact Or.inr ⟨e,True.intro,fun j hj => ⟨(d j hj).2,(d j hj).2⟩⟩

open Classical in
noncomputable def cap (C : Finset (Word X p)) (m : Word Bool p) :=
  (univ.filter fun D => Good C m D).sup Finset.card

omit [DecidableEq X] in
lemma cap_ge {C D : Finset (Word X p)} {m : Word Bool p} (g : Good C m D) :
    D.card ≤ cap C m := by
  classical
  apply le_sup (f := Finset.card)
  exact mem_filter.mpr ⟨mem_univ _,g⟩

omit [DecidableEq X] in
lemma best (C : Finset (Word X p)) (m : Word Bool p) :
    ∃ D, Good C m D ∧ D.card = cap C m := by
  classical
  let U := univ.filter fun D => Good C m D
  have e : (∅ : Finset (Word X p)) ∈ U := by
    simp [U, Good.mk (empty_subset C) (by simp) (by simp) (m := m)]
  obtain ⟨D,hD,b⟩ := exists_max_image U Finset.card ⟨_,e⟩
  have gd : Good C m D := (mem_filter.mp hD).2
  exact ⟨D,gd,le_antisymm (cap_ge gd) (Finset.sup_le b)⟩

lemma local_bound (C : Finset (Word X (p+1))) (m : Word Bool p) :
    ∑ x, cap (fibre C x) m ≤ cap C (put true m) + 2 * cap C (put false m) := by
  classical
  choose D good eq using fun x => best (fibre C x) m
  let U := univ.filter fun x => (D x).Nonempty
  simp_rw [← eq]
  by_cases many : 2 < U.card
  · have h := cap_ge (join good many)
    rw [size_pack] at h
    omega
  · have each (x : X) : (D x).card ≤ cap C (put false m) := by
      simpa [card_image_of_injective _ (put_inj _)] using cap_ge (keepOne (good x))
    have zero (x : X) (_ : x ∈ univ) (hx : x ∉ U) : (D x).card = 0 := by
      simp [U,nonempty_iff_ne_empty] at hx
      simp [hx]
    have h : ∑ x, (D x).card ≤ 2 * cap C (put false m) := by
      rw [← sum_subset (subset_univ U) zero]
      calc
        _ ≤ ∑ _ ∈ U, cap C (put false m) := sum_le_sum fun x _ => each x
        _ = U.card * cap C (put false m) := by simp
        _ ≤ _ := Nat.mul_le_mul_right _ (Nat.le_of_not_lt many)
    omega

def budget : {k : ℕ} → (Word Bool k → ℕ) → ℕ
  | 0, f => f (fun _ => false)
  | _+1, f => budget (fun m => f (put true m)) + 2 * budget (fun m => f (put false m))

lemma charge {Y : Type} [Fintype Y] (g : Y → Word Bool p → ℕ)
    (f : Word Bool p → ℕ) (h : ∀ m, ∑ y, g y m ≤ f m) :
    ∑ y, budget (g y) ≤ budget f := by
  induction p with
  | zero => exact h _
  | succ p ih =>
    have t := ih (fun y m => g y (put true m)) (fun m => f (put true m))
      (fun m => h (put true m))
    have d := ih (fun y m => g y (put false m)) (fun m => f (put false m))
      (fun m => h (put false m))
    simp only [budget, sum_add_distrib, ← mul_sum]
    exact Nat.add_le_add t (Nat.mul_le_mul_left 2 d)

lemma combine (f g : Word Bool p → ℕ) :
    budget (fun m => f m + 2 * g m) = budget f + 2 * budget g := by
  induction p with
  | zero => rfl
  | succ p ih =>
    simp only [budget]
    rw [ih (fun m => f (put true m)) (fun m => g (put true m)),
        ih (fun m => f (put false m)) (fun m => g (put false m))]
    ring

lemma mass (C : Finset (Word X p)) : C.card ≤ budget (cap C) := by
  induction p with
  | zero =>
    let m : Word Bool 0 := fun _ => false
    have g : Good C m C := by
      constructor
      · exact Subset.rfl
      · rintro ⟨x,hx⟩ _ _
        exact ⟨x,hx,fun j => Fin.elim0 j⟩
      · intro u _ v _ ne
        exact False.elim (ne (Subsingleton.elim _ _))
    exact cap_ge g
  | succ p ih =>
    have e := charge (fun x => cap (fibre C x))
      (fun m => cap C (put true m) + 2 * cap C (put false m)) (local_bound C)
    rw [combine (fun m => cap C (put true m)) (fun m => cap C (put false m))] at e
    calc
      C.card = (pack (fibre C)).card := by rw [rebuild]
      _ = ∑ x, (fibre C x).card := size_pack _
      _ ≤ ∑ x, budget (cap (fibre C x)) := sum_le_sum fun x _ => ih _
      _ ≤ _ := e

lemma flat (B : ℕ) (f : Word Bool p → ℕ) (h : ∀ m, f m ≤ B) :
    budget f ≤ 3^p * B := by
  induction p with
  | zero => simpa [budget] using h (fun _ => false)
  | succ p ih =>
    have t := ih (fun m => f (put true m)) (fun m => h (put true m))
    have d := ih (fun m => f (put false m)) (fun m => h (put false m))
    rw [budget, pow_succ]
    calc
      _ ≤ 3^p*B + 2*(3^p*B) := Nat.add_le_add t (Nat.mul_le_mul_left _ d)
      _ = _ := by ring

variable {A B : Type} [Fintype A] [Fintype B]

theorem two_message (send : Word X p → A)
    (reply : A → Word Bool p → Word X p → B) (answer : Word X p → B → ℕ)
    (exact_on : ∀ u m y t, agrees u y m t →
      answer u (reply (send u) m y) = t % 2) :
    (Fintype.card X)^p ≤ Fintype.card A * (3^p * Fintype.card B) := by
  classical
  let C := fun a => univ.filter fun u => send u = a
  have bound (a : A) (m : Word Bool p) : cap (C a) m ≤ Fintype.card B := by
    obtain ⟨D,g,rfl'⟩ := best (C a) m
    rw [← rfl']
    apply card_le_card_of_injOn (reply a m) (fun y _ => mem_univ _)
    intro y hy z hz e
    by_contra ne
    obtain ⟨u,hu,t,l,r⟩ := g.sep _ hy _ hz ne
    have h : send u = a := (mem_filter.mp hu).2
    have L := exact_on u m y _ l
    have R := exact_on u m z _ r
    rw [h,e] at L
    rw [h] at R
    omega
  calc
    _ = (univ : Finset (Word X p)).card := by simp [Word, Fintype.card_fun]
    _ = ∑ a, (C a).card := card_eq_sum_card_fiberwise fun _ _ => mem_univ (send _)
    _ ≤ ∑ _ : A, 3^p * Fintype.card B := sum_le_sum fun a _ =>
      (mass _).trans (flat _ _ (bound a))
    _ = _ := by simp

#print axioms join
#print axioms local_bound
#print axioms mass
#print axioms two_message
end OrderCut
