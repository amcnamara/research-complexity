import Mathlib.Data.Finset.Powerset
import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/- A nonconstant binary sum has a term whose coordinate set meets
   every constant certificate. The summands may be arbitrary functions
   of their indicated coordinates. -/
namespace ClauseHit

open Finset Function
abbrev Bit := ZMod 2
abbrev Word (I : Type) := I → Bool
abbrev Fn (I : Type) := Word I → Bit
variable {I J : Type} [DecidableEq I]

def Reads (U : Finset I) (f : Fn I) : Prop :=
  ∀ x y, (∀ k ∈ U, x k = y k) → f x = f y

def Flat (S : Finset I) (a : Word I) (f : Fn I) : Prop :=
  ∀ x y, (∀ k ∈ S, x k = a k) → (∀ k ∈ S, y k = a k) → f x = f y

def diff (i : I) (f : Fn I) : Fn I :=
  fun x => f (update x i true) - f (update x i false)

lemma reduce {U : Finset I} {f : Fn I} (h : Reads U f) (i : I) :
    Reads (U.erase i) (diff i f) := by
  intro x y agree
  have e (b : Bool) : f (update x i b) = f (update y i b) := by
    apply h
    intro k hk
    by_cases r : k = i
    · subst k; simp
    · simp [update_of_ne r, agree k (mem_erase.mpr ⟨r, hk⟩)]
  simp [diff, e]

lemma missing {U : Finset I} {f : Fn I} (h : Reads U f) {i : I} (hi : i ∉ U) :
    diff i f = 0 := by
  funext x
  apply sub_eq_zero.mpr
  apply h
  intro k hk
  have e : k ≠ i := fun r => hi (r ▸ hk)
  simp [update_of_ne e]

lemma change {U : Finset I} {f : Fn I} (h : Reads U f) (ne : ∃ x y, f x ≠ f y) :
    ∃ i ∈ U, diff i f ≠ 0 := by
  by_contra! hf
  obtain ⟨x,y,r⟩ := ne
  apply r
  suffices ∀ V : Finset I, V ⊆ U → ∀ z : Word I,
      (∀ k ∈ U, k ∉ V → z k = y k) → f z = f y from
    this U (Subset.refl _) x (fun k hk g => (g hk).elim)
  intro V
  induction V using Finset.induction_on with
  | empty =>
    intro _ z hz
    apply h
    exact fun k hk => hz k hk (by simp)
  | @insert i V hi ih =>
    intro hv z hz
    have d : f (update z i true) = f (update z i false) :=
      sub_eq_zero.mp (congrFun (hf i (hv (mem_insert_self i V))) z)
    have e : f z = f (update z i (y i)) := by
      conv => lhs; rw [← update_eq_self i z]
      cases z i <;> cases y i <;> first | exact d | exact d.symm | rfl
    rw [e]
    apply ih ((subset_insert _ _).trans hv)
    intro k hk hkv
    by_cases g : k = i
    · subst k; simp
    · simp [update_of_ne g, hz k hk (by simp [g, hkv])]

/-- Extend along fresh coordinates until the last nonzero mixed difference
    is constant. A constant certificate cannot miss all queried bits. -/
theorem one_term [Fintype J] (U : Finset I) (B : J → Finset I) (p : J → Fn I)
    (hp : ∀ j, Reads (B j) (p j)) (f : Fn I) (hu : Reads U f)
    (sum : ∀ x, f x = ∑ j, p j x) (ne : ∃ x y, f x ≠ f y) :
    ∃ j, p j ≠ 0 ∧ ∀ (S : Finset I) (a : Word I), Flat S a f →
      ∃ i ∈ S, i ∈ B j := by
  induction U using Finset.strongInductionOn generalizing f p with
  | _ U ih =>
    obtain ⟨i, hi, di⟩ := change hu ne
    let q : J → Fn I := fun j => diff i (p j)
    have hq : ∀ j, Reads (B j) (q j) := by
      intro j x y e
      exact reduce (hp j) i x y fun k hk => e k (mem_of_mem_erase hk)
    have sq : ∀ x, diff i f x = ∑ j, q j x := by
      intro x
      simp only [q, diff, sum, sum_sub_distrib]
    have carry (j : J) (r : q j ≠ 0) : p j ≠ 0 ∧ i ∈ B j := by
      constructor
      · intro e
        apply r
        funext x
        simp [q, e, diff]
      · by_contra e
        exact r (missing (hp j) e)
    have preserves {S : Finset I} {a : Word I} (h : Flat S a f) (r : i ∉ S)
        (x : Word I) (hx : ∀ k ∈ S, x k = a k) : diff i f x = 0 := by
      have e (b : Bool) : ∀ k ∈ S, update x i b k = a k := by
        intro k hk
        have d : k ≠ i := fun z => r (z ▸ hk)
        simp [update_of_ne d, hx k hk]
      exact sub_eq_zero.mpr (h _ _ (e true) (e false))
    by_cases g : ∃ x y, diff i f x ≠ diff i f y
    · obtain ⟨j, r, b⟩ := ih (U.erase i) (erase_ssubset hi) q hq
        (diff i f) (reduce hu i) sq g
      refine ⟨j, (carry j r).1, ?_⟩
      intro S a h
      by_cases e : i ∈ S
      · exact ⟨i, e, (carry j r).2⟩
      · apply b S a
        intro x y hx hy
        rw [preserves h e x hx, preserves h e y hy]
    · push_neg at g
      have exists_j : ∃ j, q j ≠ 0 := by
        by_contra! all
        apply di
        funext x
        simp [sq, all]
      obtain ⟨j, r⟩ := exists_j
      refine ⟨j, (carry j r).1, ?_⟩
      intro S a h
      by_cases e : i ∈ S
      · exact ⟨i, e, (carry j r).2⟩
      · exfalso
        apply di
        funext x
        exact (g x a).trans (preserves h e a (fun _ _ => rfl))

#print axioms one_term

def word (T : Finset I) : Word I := fun i => decide (i ∈ T)

def alt (U : Finset I) (f : Fn I) : ℤ :=
  ∑ T ∈ U.powerset, (-1 : ℤ)^T.card * (f (word T)).val

def hold (V : Finset I) (a : Word I) (x : Word I) : Word I :=
  fun i => if i ∈ V then x i else a i

lemma split_alt (U : Finset I) (i : I) (hi : i ∉ U) (f : Fn I) :
    alt (insert i U) f =
    alt U (fun x => f (update x i false)) - alt U (fun x => f (update x i true)) := by
  have out (T : Finset I) (h : T ∈ U.powerset) : i ∉ T :=
    fun e => hi (mem_powerset.mp h e)
  have dis : Disjoint U.powerset (U.powerset.image (insert i)) := by
    apply disjoint_left.mpr
    intro T h k
    obtain ⟨X,_,rfl⟩ := mem_image.mp k
    exact out _ h (mem_insert_self _ _)
  have inj : ∀ T ∈ U.powerset, ∀ R ∈ U.powerset, insert i T = insert i R → T = R := by
    intro T ht R hr e
    simpa [out T ht, out R hr] using congrArg (fun X : Finset I => X.erase i) e
  unfold alt
  rw [powerset_insert, sum_union dis, sum_image inj, sub_eq_add_neg, ← sum_neg_distrib]
  congr 1
  · refine sum_congr rfl fun T ht => ?_
    have e : update (word T) i false = word T := by
      have r : word T i = false := by simp [word, out T ht]
      rw [← r, update_eq_self]
    simp only [e]
  · refine sum_congr rfl fun T ht => ?_
    have e : word (insert i T) = update (word T) i true := by
      funext j
      by_cases r : j = i
      · subst j; simp [word]
      · simp [word, r, update_of_ne]
    rw [e, card_insert_of_not_mem (out _ ht), pow_succ]
    simp

lemma varying {U : Finset I} {f : Fn I} (h : alt U f ≠ 0) (hu : U.Nonempty) :
    ∃ x y, f x ≠ f y := by
  obtain ⟨i,hi⟩ := hu
  by_contra! e
  apply h
  rw [← insert_erase hi, split_alt _ _ (by simp), sub_eq_zero]
  congr 1
  funext x
  exact e _ _

lemma choose_slice {U V : Finset I} (hv : V ⊆ U) (f : Fn I) (r : Reads U f)
    (h : alt U f ≠ 0) : ∃ a, alt V (fun x => f (hold V a x)) ≠ 0 := by
  classical
  induction U using Finset.strongInductionOn generalizing f with
  | _ U ih =>
    by_cases w : V = U
    · subst V
      refine ⟨fun _ => false, ?_⟩
      have eq : (fun x => f (hold U (fun _ => false) x)) = f := by
        funext x
        exact r _ _ fun k hk => by simp [hold, hk]
      rw [eq]
      exact h
    obtain ⟨i, hi, no⟩ := (ssubset_iff_of_subset hv).mp (Finset.ssubset_iff_subset_ne.mpr ⟨hv,w⟩)
    have incl : V ⊆ U.erase i := by
      intro k hk
      exact mem_erase.mpr ⟨fun e => no (e ▸ hk), hv hk⟩
    have some_bit : ∃ b, alt (U.erase i) (fun x => f (update x i b)) ≠ 0 := by
      by_contra! e
      apply h
      rw [← insert_erase hi, split_alt _ _ (by simp), e, e, sub_self]
    obtain ⟨b,hb⟩ := some_bit
    have rb : Reads (U.erase i) (fun x => f (update x i b)) := by
      intro x y d
      apply r
      intro k hk
      by_cases e : k = i
      · subst k; simp
      · simp [update_of_ne e, d k (mem_erase.mpr ⟨e,hk⟩)]
    obtain ⟨a,ha⟩ := ih (U.erase i) (erase_ssubset hi) incl _ rb hb
    refine ⟨update a i b, ?_⟩
    have eq (x : Word I) : hold V (update a i b) x = update (hold V a x) i b := by
      funext j
      by_cases e : j = i
      · subst j; simp [hold, no]
      · simp [hold, update_of_ne e]
    simpa only [eq] using ha


def Hits (B : Finset I) (f : Fn I) : Prop :=
  ∀ S a, Flat S a f → ∃ i ∈ S, i ∈ B

def Rank (U : Finset I) (f : Fn I) : ℕ → Prop
  | 0 => ∀ x y, f x = f y
  | k+1 => ∀ B : Finset I, Hits B f → ∀ a, Rank (U \ B) (fun x => f (hold (U \ B) a x)) k

/-- Every nonzero integer alternating sum on a Boolean table of rank k
    has a cover by at most k nonzero summands of any binary list. -/
theorem cover [Fintype J] (U : Finset I) (B : J → Finset I) (p : J → Fn I)
    (hp : ∀ j, Reads (B j) (p j)) (f : Fn I) (hu : Reads U f)
    (sum : ∀ x, f x = ∑ j, p j x) {k : ℕ} (rk : Rank U f k) (h : alt U f ≠ 0) :
    ∃ T : Finset J, T.card ≤ k ∧ (∀ j ∈ T, p j ≠ 0) ∧ ∀ i ∈ U, ∃ j ∈ T, i ∈ B j := by
  classical
  induction k generalizing U f p with
  | zero =>
    have emp : U = ∅ := by
      by_contra e
      obtain ⟨x,y,r⟩ := varying h (nonempty_iff_ne_empty.mpr e)
      rw [Rank] at rk
      exact r (rk x y)
    exact ⟨∅, by simp [emp]⟩
  | succ k ih =>
    by_cases e : U = ∅
    · exact ⟨∅, by simp [e]⟩
    obtain ⟨j,hj,g⟩ := one_term U B p hp f hu sum (varying h (nonempty_iff_ne_empty.mpr e))
    let V := U \ B j
    obtain ⟨a,ha⟩ := choose_slice (show V ⊆ U from sdiff_subset) f hu h
    let q : J → Fn I := fun z x => p z (hold V a x)
    have pq : ∀ z, Reads (B z) (q z) := by
      intro z x y d
      apply hp z
      intro i hi
      simp [hold, d i hi]
    have vf : Reads V (fun x => f (hold V a x)) := by
      intro x y d
      apply congrArg f
      funext i
      by_cases hx : i ∈ V
      · simp [hold, hx, d i hx]
      · simp [hold, hx]
    rw [Rank] at rk
    obtain ⟨T,sz,live,all⟩ := ih V q pq _ vf (fun x => sum (hold V a x)) (rk (B j) g a) ha
    refine ⟨insert j T, (card_insert_le _ _).trans (Nat.succ_le_succ sz), ?_, ?_⟩
    · intro z hz
      rcases mem_insert.mp hz with rfl | old
      · exact hj
      · intro zero
        apply live z old
        funext x
        simp [q, zero]
    · intro i hi
      by_cases inside : i ∈ B j
      · exact ⟨j, mem_insert_self _ _, inside⟩
      · obtain ⟨z,hz,d⟩ := all i (mem_sdiff.mpr ⟨hi,inside⟩)
        exact ⟨z,mem_insert_of_mem hz,d⟩

def Cert (U : Finset I) (x : Word I) (P : Word I → Prop) (k : ℕ) : Prop :=
  ∃ S ⊆ U, S.card ≤ k ∧ ∀ y, (∀ i ∈ S, y i = x i) → P y

lemma descend {U B : Finset I} {a x : Word I} {P : Word I → Prop} {f : Fn I}
    (constant : ∀ y z, P y → P z → f y = f z) (hit : Hits B f)
    {k : ℕ} (c : Cert U (hold (U \ B) a x) P (k+1)) :
    Cert (U \ B) x (fun y => P (hold (U \ B) a y)) k := by
  obtain ⟨S,sub,sz,hy⟩ := c
  obtain ⟨i,hi,hb⟩ := hit S (hold (U \ B) a x)
    (fun y z ey ez => constant y z (hy y ey) (hy z ez))
  refine ⟨S \ B, sdiff_subset_sdiff sub (Subset.refl _), ?_, ?_⟩
  · have strict : S \ B ⊂ S :=
      (ssubset_iff_of_subset sdiff_subset).mpr ⟨i,hi,by simp [hb]⟩
    exact Nat.le_of_lt_succ ((card_lt_card strict).trans_le sz)
  · intro y ey
    apply hy
    intro t ht
    by_cases e : t ∈ B
    · simp [hold, e]
    · simp [hold, sub ht, e, ey t (mem_sdiff.mpr ⟨ht,e⟩)]

omit [DecidableEq I] in
lemma cert_zero {x : Word I} {P : Word I → Prop} {U : Finset I} (c : Cert U x P 0) :
    ∀ y, P y := by
  obtain ⟨S,_,sz,h⟩ := c
  have emp : S = ∅ := card_eq_zero.mp (by omega)
  exact fun y => h y (by simp [emp])

lemma binary_other : ∀ b a c : Bit, a ≠ b → c ≠ b → a = c := by decide

lemma first_rank {U : Finset I} {f : Fn I} {k : ℕ} {b : Bit}
    (short : ∀ x, f x ≠ b → Cert U x (fun y => f y ≠ b) k) : Rank U f k := by
  induction k generalizing U f with
  | zero =>
    rw [Rank]
    intro x y
    by_cases a : f x = b
    · by_cases c : f y = b
      · exact a.trans c.symm
      · exact False.elim (cert_zero (short y c) x a)
    exact binary_other b _ _ a (cert_zero (short x a) y)
  | succ k ih =>
    rw [Rank]
    intro B hit a
    apply ih
    intro x hx
    exact descend (fun _ _ => binary_other b _ _) hit (short _ hx)

/-- A first short rejection condition, then a second short condition
    of opposite colour on the surviving region. -/
theorem two_ranks {U : Finset I} {f : Fn I} {k r : ℕ} {b : Bit} (gate : Word I → Prop)
    (fail : ∀ x, ¬ gate x → f x = b)
    (early : ∀ x, ¬ gate x → Cert U x (fun y => ¬ gate y) k)
    (late : ∀ x, f x ≠ b → Cert U x (fun y => gate y → f y ≠ b) r) :
    Rank U f (r+k) := by
  classical
  induction k generalizing U f gate with
  | zero =>
    apply first_rank (b := b)
    intro x hx
    obtain ⟨S,hs,sz,h⟩ := late x hx
    have all (y : Word I) : gate y := by
      by_contra e
      exact hx (fail x (cert_zero (early y e) x))
    exact ⟨S,hs,sz, fun y d => h y d (all y)⟩
  | succ k ih =>
    rw [Nat.add_succ, Rank]
    intro B hit a
    let V := U \ B
    apply ih (fun y => gate (hold V a y)) (fun _ => fail _)
    · intro x hx
      exact descend (fun u v hu hv => (fail u hu).trans (fail v hv).symm) hit (early _ hx)
    · intro x hx
      obtain ⟨S,hs,sz,h⟩ := late (hold V a x) hx
      refine ⟨S \ B, sdiff_subset_sdiff hs (Subset.refl _), (card_le_card sdiff_subset).trans sz,
        fun y ey => h (hold V a y) ?_⟩
      intro t ht
      by_cases e : t ∈ B
      · simp [V, hold, e]
      · simp [hold, V, hs ht, e, ey t (mem_sdiff.mpr ⟨ht,e⟩)]

#print axioms cover
#print axioms two_ranks
end ClauseHit
