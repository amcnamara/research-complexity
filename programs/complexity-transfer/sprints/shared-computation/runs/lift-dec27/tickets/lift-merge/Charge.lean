import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Option
import Mathlib.Data.Fintype.Sum
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Int.Order.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset

/-! A charge for binary rectangle covers. The dummy port at the source lets the
sum run over vertices without a root exception. See chain.md for the reduction
to irredundant covers and the application to the index lift of a line. -/

namespace MergeCharge
open Finset
open scoped Classical
noncomputable section

variable {J T X Y E : Type}

structure Cover (J T X Y : Type) where
  root : J
  child : J → Bool → J ⊕ T
  rk : J ⊕ T → ℕ
  down : ∀ j k, rk (child j k) < rk (.inl j)
  incoming : ∀ v, v = .inl root ∨ ∃ j k, child j k = v
  mem : J ⊕ T → X → Y → Prop
  full : ∀ x y, mem (.inl root) x y
  cross : ∀ v x y a b, mem v x y → mem v a b → mem v x b
  cover : ∀ j x y, mem (.inl j) x y → ∃ k, mem (child j k) x y
  proper : ∀ j k, ∃ x y, mem (.inl j) x y ∧ ¬ mem (child j k) x y

namespace Cover
variable (D : Cover J T X Y)

/-- The test family is independent of routing. A sink meeting a test pair
has to carry its tag. For a designated tag, some pair of each other test
misses both projections of a sink that meets the designated test. -/
structure Tests (E : Type) where
  pair : E → X → Y → Prop
  somePair : ∀ e, ∃ x y, pair e x y
  tag : T → E
  designated : E → Prop
  sound : ∀ e x y t, pair e x y → D.mem (.inr t) x y → tag t = e
  separate : ∀ e f t, designated e → f ≠ e →
    (∃ a b, pair e a b ∧ D.mem (.inr t) a b) →
    ∃ x y, pair f x y ∧ (∀ b, ¬ D.mem (.inr t) x b) ∧ (∀ a, ¬ D.mem (.inr t) a y)

/-- If both coordinates of a parent pair miss the child projections,
the other child covers the whole parent. -/
theorem projection (j : J) (k : Bool) {x : X} {y : Y}
    (p : D.mem (.inl j) x y) (mx : ∀ b, ¬ D.mem (D.child j k) x b)
    (my : ∀ a, ¬ D.mem (D.child j k) a y) : False := by
  obtain ⟨a,b,h,miss⟩ := D.proper j (!k)
  have other : ∀ l : Bool, l ≠ k → l = !k := by
    intro l; cases l <;> cases k <;> simp
  obtain ⟨l,hl⟩ := D.cover j x b (D.cross _ _ _ _ _ p h)
  obtain ⟨r,hr⟩ := D.cover j a y (D.cross _ _ _ _ _ h p)
  rw [other l (by intro e; subst l; exact mx b hl)] at hl
  rw [other r (by intro e; subst r; exact my a hr)] at hr
  exact miss (D.cross _ _ _ _ _ hr hl)

def port : Option (J × Bool) → J ⊕ T
  | none => .inl D.root
  | some (j,k) => D.child j k

theorem onto : Function.Surjective D.port := by
  intro v
  rcases D.incoming v with h | ⟨j,k,h⟩
  · exact ⟨none,h.symm⟩
  · exact ⟨some (j,k),h⟩

/-- Break ties once, without changing the cover. -/
def turn (j : J) (x : X) (y : Y) : Bool :=
  if D.mem (D.child j true) x y then true else false

inductive Visit (x : X) (y : Y) : J ⊕ T → Prop where
  | root : Visit x y (.inl D.root)
  | step {j : J} : Visit x y (.inl j) → Visit x y (D.child j (D.turn j x y))

theorem feasible {x : X} {y : Y} {v : J ⊕ T} (h : D.Visit x y v) : D.mem v x y := by
  induction h with
  | root => exact D.full _ _
  | @step j _ ih =>
    obtain ⟨b,hb⟩ := D.cover j _ _ ih
    unfold turn
    split
    · assumption
    · cases b
      · exact hb
      · contradiction

theorem terminal (x : X) (y : Y) : ∃ t, D.Visit x y (.inr t) := by
  suffices ∀ v, D.Visit x y v → ∃ t, D.Visit x y (.inr t) from this _ .root
  intro v
  induction v using (measure D.rk).wf.induction with
  | h v ih =>
    intro hv
    cases v with
    | inr t => exact ⟨t,hv⟩
    | inl j => exact ih _ (D.down j _) (.step hv)

variable [Fintype J]

def degree (v : J ⊕ T) := (univ.filter fun p => D.port p = v).card

theorem positive (v : J ⊕ T) : 0 < D.degree v := by
  obtain ⟨p,hp⟩ := D.onto v
  exact card_pos.mpr ⟨p,mem_filter.mpr ⟨mem_univ _,hp⟩⟩

theorem predecessor {x : X} {y : Y} {j : J} {k : Bool}
    (one : D.degree (D.child j k) = 1) (h : D.Visit x y (D.child j k)) :
    D.Visit x y (.inl j) ∧ D.turn j x y = k := by
  obtain ⟨p,hp⟩ := card_eq_one.mp one
  have uniq : ∀ q, D.port q = D.child j k → q = some (j,k) := by
    have eq : ∀ q, D.port q = D.child j k → q = p := by
      intro q heq
      have hm : q ∈ univ.filter (fun r => D.port r = D.child j k) :=
        mem_filter.mpr ⟨mem_univ q, heq⟩
      rwa [hp, mem_singleton] at hm
    intro q e
    exact (eq _ e).trans (eq (some (j,k)) rfl).symm
  generalize hv : D.child j k = v at h
  cases h with
  | root => exact absurd (uniq none hv.symm) (by simp)
  | @step i prev =>
    have e := uniq (some (i,D.turn i x y)) hv.symm
    simp only [Option.some.injEq, Prod.mk.injEq] at e
    obtain ⟨rfl,rfl⟩ := e
    exact ⟨prev,rfl⟩

variable {D} (P : D.Tests E)

/-- A singleton tag marks v if all chosen routes of its tests pass v. -/
def Mark (v : J ⊕ T) (e : E) :=
  (∀ t u, P.tag t = e → P.tag u = e → t = u) ∧
  ∀ x y, P.pair e x y → D.Visit x y v

def Active (v : J ⊕ T) := ∃ e, Mark P v e

def SelectedSink (v : J ⊕ T) :=
  ∃ t e, v = Sum.inr t ∧ Mark P v e ∧ P.designated e

omit [Fintype J] in
theorem selectedActive {v : J ⊕ T} : SelectedSink P v → Active P v := by
  rintro ⟨_,e,_,he,_⟩
  exact ⟨e,he⟩

theorem up {j : J} {k : Bool} {e : E}
    (d : D.degree (D.child j k) = 1) (h : Mark P (D.child j k) e) :
    Mark P (.inl j) e ∧ ∀ x y, P.pair e x y → D.turn j x y = k := by
  constructor
  · exact ⟨h.1,fun x y p => (D.predecessor d (h.2 x y p)).1⟩
  · exact fun x y p => (D.predecessor d (h.2 x y p)).2

omit [Fintype J] in
theorem avoid {j : J} {k : Bool} {e f : E} {t : T} (v : D.child j k = Sum.inr t)
    (he : Mark P (D.child j k) e) (de : P.designated e)
    (hf : Mark P (.inl j) f) : f = e := by
  by_contra ne
  obtain ⟨a,b,hab⟩ := P.somePair e
  rw [v] at he
  obtain ⟨x,y,hp,hx,hy⟩ := P.separate e f t de ne
    ⟨a,b,hab,D.feasible (he.2 a b hab)⟩
  apply D.projection j k (D.feasible (hf.2 x y hp))
  · rwa [v]
  · rwa [v]

theorem sibling {j : J} {k l : Bool} (kl : k ≠ l)
    (hk : SelectedSink P (D.child j k)) (dk : D.degree (D.child j k) = 1) :
    ¬ SelectedSink P (D.child j l) ∧
    (D.degree (D.child j l) = 1 → ¬ Active P (D.child j l)) := by
  obtain ⟨t,e,hv,he,de⟩ := hk
  obtain ⟨mp,tk⟩ := up P dk he
  constructor
  · rintro ⟨s,f,hw,hf,df⟩
    have ef := avoid P hw hf df mp
    obtain ⟨x,y,p⟩ := P.somePair f
    subst f
    have eq := P.sound e x y s p (hw ▸ D.feasible (hf.2 x y p))
    have et := P.sound e x y t p (hv ▸ D.feasible (he.2 x y p))
    have same := hf.1 s t eq et
    have hh : D.child j l = D.child j k := by rw [hw,hv,same]
    obtain ⟨i,hi⟩ := card_eq_one.mp dk
    have lin : some (j,l) ∈ univ.filter (fun r => D.port r = D.child j k) :=
      mem_filter.mpr ⟨mem_univ _,hh⟩
    have kin : some (j,k) ∈ univ.filter (fun r => D.port r = D.child j k) :=
      mem_filter.mpr ⟨mem_univ _,rfl⟩
    rw [hi,mem_singleton] at lin kin
    exact kl (congrArg Prod.snd (Option.some.inj (kin.trans lin.symm)))
  · rintro dl ⟨f,hf⟩
    obtain ⟨par,tl⟩ := up P dl hf
    have fe := avoid P hv he de par
    subst f
    obtain ⟨x,y,p⟩ := P.somePair e
    exact kl ((tk x y p).symm.trans (tl x y p))

def weight (v : J ⊕ T) : ℤ :=
  if SelectedSink P v then -2 else if Active P v then 0 else 2

def charge (v : J ⊕ T) : ℤ :=
  if D.degree v = 1 then weight P v else if SelectedSink P v then 1 else 2

theorem charge_cases (j : J) (k l : Bool) (kl : k ≠ l) :
    (charge P (D.child j k) = -2 ∧ charge P (D.child j l) = 2 ∧ Active P (.inl j)) ∨
    (charge P (D.child j k) = 0 ∧ Active P (.inl j)) ∨
    1 ≤ charge P (D.child j k) := by
  by_cases dk : D.degree (D.child j k) = 1
  · by_cases sel : SelectedSink P (D.child j k)
    · left
      obtain ⟨no,quiet⟩ := sibling P kl sel dk
      obtain ⟨e,he⟩ := selectedActive P sel
      refine ⟨by simp [charge,dk,weight,sel], ?_, e,(up P dk he).1⟩
      by_cases dl : D.degree (D.child j l) = 1
      · simp [charge,dl,weight,no,quiet dl]
      · simp [charge,dl,no]
    · right
      by_cases a : Active P (D.child j k)
      · left
        refine ⟨by simp [charge,dk,weight,sel,a], ?_⟩
        obtain ⟨e,he⟩ := a
        exact ⟨e,(up P dk he).1⟩
      · right; simp [charge,dk,weight,sel,a]
  · right; right
    by_cases a : SelectedSink P (D.child j k) <;> simp [charge,dk,a]

theorem balance (j : J) :
    weight P (.inl j) ≤ charge P (D.child j true) + charge P (D.child j false) := by
  have left := charge_cases P j true false (by decide)
  have right := charge_cases P j false true (by decide)
  have cold : ¬ SelectedSink P (.inl j) := by simp [SelectedSink]
  rw [weight, if_neg cold]
  by_cases a : Active P (.inl j)
  · rw [if_pos a]; omega
  · simp only [a, and_false, false_or, if_false] at left right ⊢
    omega

theorem incoming_charge (v : J ⊕ T) :
    (D.degree v : ℤ) * charge P v ≤ weight P v + 4 * ((D.degree v : ℤ) - 1) := by
  have pos := D.positive v
  by_cases d : D.degree v = 1
  · simp [charge,d]
  by_cases h : SelectedSink P v
  · simp only [charge,d,if_false,h,if_true,weight]; omega
  by_cases a : Active P v <;>
    simp only [charge,d,if_false,h,weight,a,if_true] <;> omega

variable [Fintype T]

theorem degree_sum :
    ∑ v, (D.degree v : ℤ) = 2 * (Fintype.card J : ℤ) + 1 := by
  rw [← Nat.cast_sum]
  unfold degree
  rw [sum_card_fiberwise_eq_card_filter]
  simp [Fintype.card_option, Fintype.card_prod, mul_comm]

theorem sum_over_ports :
    ∑ p, charge P (D.port p) =
      ∑ v, (D.degree v : ℤ) * charge P v := by
  rw [← sum_fiberwise univ D.port (fun p => charge P (D.port p))]
  refine sum_congr rfl fun v _ => ?_
  calc
    _ = ∑ _p ∈ univ.filter (fun p => D.port p = v), charge P v :=
      sum_congr rfl fun p hp => congrArg (charge P) (mem_filter.mp hp).2
    _ = _ := by rw [sum_const,nsmul_eq_mul]; rfl

theorem global_balance :
    0 ≤ (∑ t, weight P (.inr t)) +
      4 * ((Fintype.card J : ℤ) + 1 - Fintype.card T) := by
  have root : 0 ≤ charge P (.inl D.root) := by
    have h : ¬ SelectedSink P (.inl D.root) := by simp [SelectedSink]
    unfold charge weight
    simp only [h,if_false]
    split_ifs <;> decide
  have tails : (∑ j, weight P (.inl j)) ≤ ∑ p, charge P (D.port p) := by
    rw [Fintype.sum_option, Fintype.sum_prod_type]
    simp only [Fintype.sum_bool, port]
    exact le_add_of_nonneg_of_le root (sum_le_sum fun j _ => balance P j)
  rw [sum_over_ports] at tails
  have heads := sum_le_sum (s := univ) (fun v _ => incoming_charge P v)
  rw [sum_add_distrib, ← mul_sum, sum_sub_distrib, degree_sum, sum_const, card_univ,
    Fintype.card_sum, nsmul_eq_mul, mul_one, Nat.cast_add, Fintype.sum_sum_type (weight P)] at heads
  omega

omit [Fintype J] [Fintype T] in
theorem surjective_tag : Function.Surjective P.tag := by
  intro e
  obtain ⟨x,y,p⟩ := P.somePair e
  obtain ⟨t,h⟩ := D.terminal x y
  exact ⟨t,P.sound e x y t p (D.feasible h)⟩

omit [Fintype J] in
/-- A singleton tag fixes its sink. Two or more copies are paid for
by the number of extra sinks in this fiber. -/
theorem fiber (e : E) :
    (∑ t ∈ univ.filter (fun t => P.tag t = e), weight P (.inr t)) ≤
      6 * (((univ.filter (fun t => P.tag t = e)).card : ℤ) - 1) -
        2 * (if P.designated e then 1 else 0) := by
  let F := univ.filter (fun t => P.tag t = e)
  change (∑ t ∈ F, weight P (.inr t)) ≤ 6 * ((F.card : ℤ) - 1) - _
  obtain ⟨t,ht⟩ := surjective_tag P e
  have pos : 0 < F.card := card_pos.mpr ⟨t,mem_filter.mpr ⟨mem_univ _,ht⟩⟩
  by_cases one : F.card = 1
  · obtain ⟨s,hs⟩ := card_eq_one.mp one
    have eq : ∀ u, P.tag u = e → u = s := by
      intro u hu
      have h : u ∈ F := mem_filter.mpr ⟨mem_univ _,hu⟩
      rwa [hs,mem_singleton] at h
    have mark : Mark P (.inr s) e := by
      refine ⟨fun u v hu hv => (eq u hu).trans (eq v hv).symm, ?_⟩
      intro x y p
      obtain ⟨u,h⟩ := D.terminal x y
      rwa [← eq u (P.sound e x y u p (D.feasible h))]
    rw [one,hs,sum_singleton]
    have a : Active P (.inr s) := ⟨e,mark⟩
    by_cases d : P.designated e
    · have h : SelectedSink P (.inr s) := ⟨s,e,rfl,mark,d⟩
      simp [weight,h,d]
    · simp only [weight,a,if_true,d,if_false]
      split <;> omega
  · have ub : (∑ t ∈ F, weight P (.inr t)) ≤ ∑ _t ∈ F, (2 : ℤ) := by
      refine sum_le_sum fun t _ => ?_
      unfold weight
      split_ifs <;> decide
    rw [sum_const,nsmul_eq_mul] at ub
    split <;> omega

variable [Fintype E]

/-- Number of designated tags, including those duplicated in the DAG. -/
def count := (univ.filter P.designated).card

omit [Fintype J] in
theorem sinks :
    (∑ t, weight P (.inr t)) ≤
      6 * ((Fintype.card T : ℤ) - Fintype.card E) - 2 * count P := by
  have h := sum_le_sum (s := univ) fun e _ => fiber P e
  rw [sum_fiberwise univ P.tag (fun t => weight P (.inr t)), sum_sub_distrib,
    ← mul_sum, ← mul_sum, sum_sub_distrib, ← Nat.cast_sum,
    sum_card_fiberwise_eq_card_filter univ univ P.tag, sum_const, nsmul_eq_mul,
    mul_one, card_univ, sum_boole] at h
  simpa [count] using h

/-- T ≥ L and N ≤ 2 r + 3 d, in subtraction-free form. In particular
the size is at least 2 L - 1 + ceil (N / 2), for all irredundant covers. -/
theorem bound :
    Fintype.card E ≤ Fintype.card T ∧
    count P + 3 * Fintype.card E ≤ 2 * Fintype.card J + Fintype.card T + 2 ∧
    4 * Fintype.card E + count P ≤ 2 * (Fintype.card (J ⊕ T) + 1) := by
  have h := Fintype.card_le_of_surjective P.tag (surjective_tag P)
  have g := global_balance P
  have s := sinks P
  rw [Fintype.card_sum]
  omega

theorem twoAddresses (n : ℕ) (hn : 1 ≤ n) (tags : Fintype.card E = 4*n)
    (designated : count P = 4*(n-1)) :
    10*n ≤ Fintype.card (J ⊕ T) + 3 ∧
      (10*n = Fintype.card (J ⊕ T) + 3 → Fintype.card T = 4*n) := by
  have h := bound P
  rw [Fintype.card_sum] at h ⊢
  omega

#print axioms MergeCharge.Cover.bound
#print axioms MergeCharge.Cover.twoAddresses

end Cover
end
end MergeCharge
