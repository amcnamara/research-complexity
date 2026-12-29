import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Prod
import Mathlib.Data.Fintype.Card

namespace ResponseRank
open Finset
open scoped Classical

variable {Z : Type}
abbrev V (Z : Type) := Z → Bool
def add (x y : V Z) : V Z := fun i => x i ^^ y i
def bit (b : Bool) : V Z := fun _ => b

structure Closed (A : Finset (V Z)) : Prop where
  const : ∀ b, bit b ∈ A
  sum : ∀ {x y}, x ∈ A → y ∈ A → add x y ∈ A

/-- A triangular pattern forces at least 2^k different sums. -/
theorem triangular (k : ℕ) (A : Finset (V Z)) (zero : bit false ∈ A)
    (sum : ∀ {x y}, x ∈ A → y ∈ A → add x y ∈ A)
    (d : Fin k → V Z) (z : Fin k → Z)
    (hm : ∀ i, d i ∈ A) (diag : ∀ i, d i (z i) = true)
    (upper : ∀ i j, i < j → d j (z i) = false) : 2^k ≤ A.card := by
  induction k generalizing A with
  | zero => simpa using card_pos.mpr (show A.Nonempty from ⟨_,zero⟩)
  | succ k ih =>
    let B := A.filter (fun x => x (z 0) = false)
    have hb : ∀ x, x ∈ B ↔ x ∈ A ∧ x (z 0) = false := fun _ => mem_filter
    have low : 2^k ≤ B.card := by
      apply ih B ((hb _).mpr ⟨zero,rfl⟩) _ (fun i => d i.succ) (fun i => z i.succ)
      · exact fun i => (hb _).mpr ⟨hm _,upper 0 i.succ (Fin.succ_pos i)⟩
      · exact fun _ => diag _
      · exact fun i j h => upper i.succ j.succ (Fin.succ_lt_succ_iff.mpr h)
      · intro x y hx hy
        obtain ⟨a,b⟩ := (hb x).mp hx
        obtain ⟨c,e⟩ := (hb y).mp hy
        exact (hb _).mpr ⟨sum a c, by simp [add,b,e]⟩
    let f : V Z × Bool → V Z := fun (x,b) => if b then add x (d 0) else x
    have big : (B ×ˢ (univ : Finset Bool)).card ≤ A.card := by
      apply card_le_card_of_injOn f
      · rintro ⟨x,b⟩ h
        have hx := ((hb x).mp (mem_product.mp h).1).1
        cases b
        · exact hx
        · exact sum hx (hm 0)
      · rintro ⟨x,b⟩ hx ⟨y,c⟩ hy eq
        have h₁ := ((hb x).mp (mem_product.mp hx).1).2
        have h₂ := ((hb y).mp (mem_product.mp hy).1).2
        have e := congrFun eq (z 0)
        cases b <;> cases c <;> simp [f, h₁, h₂, add, diag] at e eq ⊢
        · exact eq
        · funext t
          have e' := congrFun eq t
          cases v : d 0 t <;> simp [add,v] at e' <;> exact e'
    rw [card_product, card_univ, Fintype.card_bool] at big
    rw [pow_succ]
    omega

/-- A two-to-one parametrization, stated without counting any ranks. -/
theorem double {α β : Type} (D : Finset α) (f : α → β)
    (other : ∀ a ∈ D, ∃ b ∈ D, f b = f a ∧ a ≠ b) :
    (D.image f).card * 2 ≤ D.card := by
  have lifts : ∀ y : β, y ∈ D.image f →
      ∃ g : Bool → α, (∀ i, g i ∈ D ∧ f (g i) = y) ∧ g false ≠ g true := by
    intro y hy
    obtain ⟨a,ha,rfl⟩ := mem_image.mp hy
    obtain ⟨b,hb,e,n⟩ := other a ha
    refine ⟨fun i => if i then b else a, ?_, n⟩
    intro i
    cases i
    · exact ⟨ha,rfl⟩
    · exact ⟨hb,e⟩
  let g (y : ↥(D.image f)) := (lifts y.val y.property).choose
  have hg (y : ↥(D.image f)) :
      (∀ i, g y i ∈ D ∧ f (g y i) = y.val) ∧ g y false ≠ g y true :=
    (lifts y.val y.property).choose_spec
  suffices ((D.image f).attach ×ˢ (univ : Finset Bool)).card ≤ D.card by
    simpa using this
  apply card_le_card_of_injOn (fun p => g p.1 p.2)
  · exact fun p _ => ((hg p.1).1 p.2).1
  · rintro ⟨x,i⟩ _ ⟨y,j⟩ _ (h : g x i = g y j)
    have e : x = y := Subtype.ext (((hg x).1 i).2.symm.trans
      ((congrArg f h).trans ((hg y).1 j).2))
    subst y
    have n := (hg x).2
    cases i <;> cases j <;> first | rfl | exact False.elim (n h) | exact False.elim (n h.symm)

abbrev Args (Z : Type) := V Z × V Z × Bool

def mix (X Y : V Z) (p : Args Z) : V Z :=
  fun z => p.2.2 ^^ (p.1 z && Y z) ^^ (p.2.1 z && X z)

noncomputable def space (A B : Finset (V Z)) (X Y : V Z) :=
  (A ×ˢ B ×ˢ (univ : Finset Bool)).image (mix X Y)

variable {A B : Finset (V Z)} {X Y : V Z}

theorem member (X Y : V Z) {u v : V Z} (hu : u ∈ A) (hv : v ∈ B) (b : Bool) :
    mix X Y (u,v,b) ∈ space A B X Y :=
  mem_image.mpr ⟨(u,v,b), mem_product.mpr ⟨hu, mem_product.mpr ⟨hv,mem_univ _⟩⟩, rfl⟩

theorem closed_mix (ha : Closed A) (hb : Closed B) (X Y : V Z) :
    Closed (space A B X Y) := by
  constructor
  · intro b
    have h := member X Y (ha.const false) (hb.const false) b
    have e : bit b = mix X Y (bit false,bit false,b) := by
      funext z
      simp [mix,bit]
    rw [e]
    exact h
  · intro x y hx hy
    obtain ⟨⟨u,v,b⟩,hp,rfl⟩ := mem_image.mp hx
    obtain ⟨⟨s,t,c⟩,hq,rfl⟩ := mem_image.mp hy
    simp only [mem_product] at hp hq
    have h := member X Y (ha.sum hp.1 hq.1) (hb.sum hp.2.1 hq.2.1) (b ^^ c)
    suffices add (mix X Y (u,v,b)) (mix X Y (s,t,c)) =
        mix X Y (add u s, add v t, b ^^ c) by rw [this]; exact h
    funext z
    simp only [mix,add]
    cases b <;> cases c <;> cases u z <;> cases v z <;> cases s z <;>
      cases t z <;> cases X z <;> cases Y z <;> decide

theorem card_mix [Nonempty Z] (ha : Closed A) (hb : Closed B) (hx : X ∈ A) (hy : Y ∈ B) :
    (space A B X Y).card ≤ A.card * B.card := by
  let D := A ×ˢ B ×ˢ (univ : Finset Bool)
  have other : ∀ p ∈ D, ∃ q ∈ D, mix X Y q = mix X Y p ∧ p ≠ q := by
    rintro ⟨u,v,c⟩ hp
    simp only [D,mem_product] at hp
    by_cases zero : X = bit false ∧ Y = bit false
    · obtain ⟨rfl,rfl⟩ := zero
      · obtain ⟨z⟩ := (inferInstance : Nonempty Z)
        refine ⟨(add u (bit true),v,c), mem_product.mpr ⟨ha.sum hp.1 (ha.const true),
          mem_product.mpr hp.2⟩, ?_, ?_⟩
        · funext w
          simp [mix,bit]
        · intro h
          have e := congrFun (congrArg Prod.fst h) z
          simp [add,bit] at e
    · refine ⟨(add u X,add v Y,c), mem_product.mpr ⟨ha.sum hp.1 hx,
        mem_product.mpr ⟨hb.sum hp.2.1 hy,hp.2.2⟩⟩, ?_, ?_⟩
      · funext z
        simp only [mix,add]
        cases c <;> cases u z <;> cases v z <;> cases X z <;> cases Y z <;> decide
      · intro h
        apply zero
        constructor
        · funext z
          have e := congrFun (congrArg Prod.fst h) z
          cases k : u z <;> simpa [add,bit,k] using e.symm
        · funext z
          have e := congrFun (congrArg (fun p => p.2.1) h) z
          cases k : v z <;> simpa [add,bit,k] using e.symm
  have h := double D (mix X Y) other
  change (space A B X Y).card * 2 ≤ D.card at h
  simp only [D,card_product,card_univ,Fintype.card_bool, ← Nat.mul_assoc] at h
  omega

/-- Negations of inputs are absorbed by closure under adding one. -/
def parent (xorGate : Bool) (u v : V Z) : V Z :=
  fun i => if xorGate then u i ^^ v i else u i && v i

/-- Each child covers both its baseline and every single variation.
    One can alter just one input subtree at a time. -/
theorem combine [Nonempty Z] (ha : Closed A) (hb : Closed B) (hx : X ∈ A) (hy : Y ∈ B)
    (op : Bool) :
    ∃ C : Finset (V Z), Closed C ∧ C.card ≤ A.card * B.card ∧
      (∀ u ∈ A, parent op u Y ∈ C) ∧ (∀ v ∈ B, parent op X v ∈ C) := by
  cases op
  · refine ⟨space A B X Y, closed_mix ha hb X Y, card_mix ha hb hx hy, ?_, ?_⟩
    · intro u hu
      have e : parent false u Y = mix X Y (u,bit false,false) := by
        funext z
        simp [parent, mix, bit]
      rw [e]
      exact member X Y hu (hb.const false) false
    · intro v hv
      have e : parent false X v = mix X Y (bit false,v,false) := by
        funext z
        simp [parent, mix, bit, Bool.and_comm]
      rw [e]
      exact member X Y (ha.const false) hv false
  · let T : V Z := bit true
    have step (u v : V Z) (hu : u ∈ A) (hv : v ∈ B) :
        parent true u v ∈ space A B T T := by
      have e : parent true u v = mix T T (u,v,false) := by
        funext z
        simp [parent,mix,T,bit]
      rw [e]
      exact member T T hu hv false
    exact ⟨space A B T T,closed_mix ha hb T T,card_mix ha hb (ha.const true) (hb.const true),
      fun u hu => step u Y hu hy, fun v hv => step X v hx hv⟩

/-- Conversion of the local and global estimates. -/
theorem capacity (p k : ℕ) (A : Finset (V Z)) (ha : Closed A)
    (small : A.card ≤ 2^(2*p))
    (d : Fin k → V Z) (z : Fin k → Z)
    (hm : ∀ i, d i ∈ A) (diag : ∀ i, d i (z i) = true)
    (upper : ∀ i j, i < j → d j (z i) = false) : k ≤ 2*p :=
  (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp
    ((triangular k A (ha.const false) ha.sum d z hm diag upper).trans small)

theorem trade (n a b c p q e g : ℕ) (localBound : 2*n ≤ a+b+2*q)
    (pureCrossings : b ≤ c) (ports : q+2*a ≤ p) (fanout : p ≤ c+2*e)
    (wires : e+2*n ≤ g+1) : 10*n ≤ 3*c+4*(g+1) := by omega

#print axioms triangular
#print axioms double
#print axioms closed_mix
#print axioms card_mix
#print axioms combine
#print axioms capacity
#print axioms trade

/-- At full transcript saturation the receiver cannot send any bit.
    Labels on both sides include the empty choice e. -/
theorem saturation {I : Type} {k : ℕ} (e : I) (t : I → I → Fin k → Bool)
    (onto : ∀ w, ∃ i, t i i = w)
    (rect : ∀ a b c d, t a b = t c d → t a d = t c d)
    (different : ∀ i, i ≠ e → t e i ≠ t i i)
    (j : Fin k)
    (sends : ∀ a b c, (∀ l, l < j → t a b l = t c b l) → t a b j = t c b j) :
    False := by
  have empty (b : I) : t e b = t e e := by
    obtain ⟨i,hi⟩ := onto (t e b)
    by_cases h : i = e
    · subst i
      exact hi.symm
    · exact False.elim (different i h (rect e b i i hi.symm))
  obtain ⟨a,ha⟩ := onto (fun l => if l = j then !(t e e l) else t e e l)
  have e' := sends a a e (by
    intro l h
    rw [ha,empty a]
    have hl : l ≠ j := by omega
    simp [hl])
  rw [ha,empty a] at e'
  simp at e'

theorem oneway (n c a q es er g : ℕ) (sender : n ≤ c+es)
    (receiver : n ≤ a+2*q) (ports : q+2*a ≤ c+2*er)
    (wires : es+er+2*n ≤ g+1) : 13*n ≤ 6*c+4*(g+1) := by omega

#print axioms saturation
#print axioms oneway

end ResponseRank
