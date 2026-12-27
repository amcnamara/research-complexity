import Std

/- A cube carries a zero and a translation operation. Use bitwise XOR on
   Boolean inputs. Adjoining one bit records the output of a shared gate. -/
namespace Paired
class Cube (X : Type) where
  zero : X
  shift : X → X → X
  right_zero : ∀ x, shift x zero = x
open Cube

variable {X : Type} [Cube X]

instance prodBit : Cube (X × Bool) where
  zero := (zero, false)
  shift p q := (shift p.1 q.1, p.2 ^^ q.2)
  right_zero := by intro p; simp [right_zero]

def Aff (a : X → Bool) : Prop :=
  ∀ v, ∃ t, ∀ x, a (shift x v) = (a x ^^ t)

theorem Aff.con (c : Bool) : Aff (fun _ : X => c) :=
  fun _ => ⟨false, by simp⟩

theorem Aff.plus {a b : X → Bool} (ha : Aff a) (hb : Aff b) :
    Aff (fun x => a x ^^ b x) := by
  intro v
  obtain ⟨p, hp⟩ := ha v
  obtain ⟨q, hq⟩ := hb v
  refine ⟨p ^^ q, fun x => ?_⟩
  simp only [hp, hq]
  cases p <;> cases q <;> cases a x <;> cases b x <;> rfl

theorem Aff.lift {a : X → Bool} (ha : Aff a) : Aff (fun w : X × Bool => a w.1) := by
  intro v
  obtain ⟨p, hp⟩ := ha v.1
  exact ⟨p, fun x => hp x.1⟩

theorem Aff.last : Aff (fun w : X × Bool => w.2) := fun v => ⟨v.2, fun _ => rfl⟩

theorem Aff.slice {a : X × Bool → Bool} (ha : Aff a) (z : Bool) :
    Aff (fun x => a (x,z)) := by
  intro v
  obtain ⟨p, hp⟩ := ha (v,false)
  refine ⟨p, fun x => ?_⟩
  have h := hp (x,z)
  change a (shift x v, z ^^ false) = _ at h
  simpa using h

/-- Sums of products of at most n affine factors. -/
inductive Low : Nat → (X → Bool) → Prop
  | con (n : Nat) (c : Bool) : Low n (fun _ => c)
  | add {n f g} (hf : Low n f) (hg : Low n g) : Low n (fun x => f x ^^ g x)
  | step {n a f} (ha : Aff a) (hf : Low n f) : Low (n+1) (fun x => a x && f x)

theorem Low.up {f : X → Bool} {n} (h : Low n f) : Low (n+1) f := by
  simpa using Low.step (Aff.con true) h

theorem Aff.low {a : X → Bool} (ha : Aff a) : Low 1 a := by
  simpa using Low.step ha (Low.con 0 true)

theorem Low.mul {f g : X → Bool} {n m} (hf : Low n f) (hg : Low m g) :
    Low (n+m) (fun x => f x && g x) := by
  induction hg with
  | con m c =>
    cases c
    · simpa using (Low.con (X := X) (n+m) false)
    simp only [Bool.and_true]
    induction m with
    | zero => exact hf
    | succ m ih => exact ih.up
  | add ha hb ia ib =>
    have dist : ∀ x y z : Bool, (x && (y ^^ z)) = ((x && y) ^^ (x && z)) := by decide
    simp only [dist]
    exact ia.add ib
  | @step m a b ha hb ih =>
    have sw : ∀ x y z : Bool, (x && (y && z)) = (y && (x && z)) := by decide
    exact (show (fun x => f x && (a x && b x)) = (fun x => a x && (f x && b x))
      from funext fun _ => sw _ _ _) ▸ Low.step ha ih

theorem Low.slice {f : X × Bool → Bool} {n} (h : Low n f) (z : Bool) :
    Low n (fun x => f (x,z)) := by
  induction h with
  | con n c => exact Low.con n c
  | add _ _ i j => exact i.add j
  | step ha _ i => exact Low.step (ha.slice z) i

def sumBit (f : X × Bool → Bool) (x : X) := f (x,false) ^^ f (x,true)

theorem Low.sumBit {f : X × Bool → Bool} {n} (h : Low n f) :
    Low (n-1) (Paired.sumBit f) ∧ (n = 0 → Paired.sumBit f = fun _ => false) := by
  induction h with
  | con n c =>
    cases c <;> exact ⟨Low.con _ false, fun _ => rfl⟩
  | @add n f g hf hg i j =>
    have he : Paired.sumBit (fun w => f w ^^ g w) =
        fun x => Paired.sumBit f x ^^ Paired.sumBit g x := by
      funext x
      exact (by decide : ∀ a b c d : Bool,
        ((a ^^ b) ^^ (c ^^ d)) = ((a ^^ c) ^^ (b ^^ d))) _ _ _ _
    rw [he]
    exact ⟨i.1.add j.1, fun hn => by rw [i.2 hn, j.2 hn]; rfl⟩
  | @step n a f ha hf i =>
    obtain ⟨c, hc⟩ := ha (zero, true)
    have he : Paired.sumBit (fun w => a w && f w) =
        fun x => (c && f (x,true)) ^^ (a (x,false) && Paired.sumBit f x) := by
      funext x
      have h := hc (x,false)
      change a (shift x zero, false ^^ true) = (a (x,false) ^^ c) at h
      rw [right_zero] at h
      change a (x,true) = _ at h
      simp only [Paired.sumBit, h]
      cases c <;> cases a (x,false) <;> cases f (x,false) <;> cases f (x,true) <;> rfl
    rw [he, Nat.add_sub_cancel]
    refine ⟨Low.add ?_ ?_, by omega⟩
    · cases c
      · simpa using (Low.con (X := X) n false)
      simpa using hf.slice true
    · cases n with
      | zero =>
        rw [i.2 rfl]
        simpa using (Low.con (X := X) 0 false)
      | succ n => exact Low.step (ha.slice false) i.1

theorem Aff.scale {a : X → Bool} (ha : Aff a) (c : Bool) :
    Aff (fun x => a x && c) := by
  cases c
  · simpa using (Aff.con (X := X) false)
  simpa using ha

/-- z is the base value and d the change of the same AND. -/
def check (a b z p q d : Bool) :=
  (z == (a && b)) && ((z ^^ d) == ((a ^^ p) && (b ^^ q)))

theorem changed : ∀ a b z p q d : Bool, (p || q) = true →
    check a b z p q d =
      ((true ^^ (d ^^ (p && q)) ^^ (a && q) ^^ (b && p)) &&
       (true ^^ z ^^ ((if p then a else b) && d))) := by decide

theorem check_low {a b z : X → Bool} (ha : Aff a) (hb : Aff b) (hz : Aff z)
    (p q d : Bool) : Low 2 (fun x => check (a x) (b x) (z x) p q d) := by
  by_cases h : (p || q) = true
  · have hr : Aff (fun x => if p then a x else b x) := by cases p; exact hb; exact ha
    simp only [changed _ _ _ _ _ _ h]
    exact Low.step ((((Aff.con true).plus (Aff.con (d ^^ (p && q)))).plus
      (ha.scale q)).plus (hb.scale p)) (((Aff.con true).plus hz).plus (hr.scale d)).low
  · obtain ⟨rfl, rfl⟩ : p = false ∧ q = false := by
      cases p <;> cases q <;> simp_all
    cases d
    · have h0 : ∀ a b z, check a b z false false false =
          ((true ^^ z) ^^ (a && b)) := by decide
      simp only [h0]
      exact ((Aff.con true).plus hz).low.up.add (Low.step ha hb.low)
    · have h1 : ∀ a b z, check a b z false false true = false := by decide
      simp only [h1]
      exact Low.con _ _

/-- Any affine port can use all the current coordinates, including every
    earlier AND output. An extension keeps the old coordinates. -/
inductive Circuit : (Y : Type) → [Cube Y] → Nat → (Y → Bool) → Prop
  | done {Y : Type} [Cube Y] {a : Y → Bool} : Aff a → Circuit Y 0 a
  | gate {Y : Type} [Cube Y] {a b : Y → Bool} {g : Nat} {f : Y × Bool → Bool} :
      Aff a → Aff b → Circuit (Y × Bool) g f →
      Circuit Y (g+1) (fun x => f (x, a x && b x))

def term (a b : X → Bool) (v : X) (p q d : Bool)
    (f : X × Bool → Bool) (w : X × Bool) :=
  (f w && f (shift w (v,d))) && check (a w.1) (b w.1) w.2 p q d

/-- There is a unique consistent pair of gate value and change. -/
theorem expand : ∀ a b p q u v r s : Bool,
    (((if a && b then v else u) && (if (a ^^ p) && (b ^^ q) then s else r))) =
    (((u && r && check a b false p q false) ^^ (v && s && check a b true p q false)) ^^
     ((u && s && check a b false p q true) ^^ (v && r && check a b true p q true))) := by
  decide

theorem split {a b : X → Bool} {v : X} {p q : Bool}
    (hp : ∀ x, a (shift x v) = (a x ^^ p)) (hq : ∀ x, b (shift x v) = (b x ^^ q))
    (f : X × Bool → Bool) :
    (fun x => f (x, a x && b x) && f (shift x v, a (shift x v) && b (shift x v))) =
      (fun x => sumBit (term a b v p q false f) x ^^ sumBit (term a b v p q true f) x) := by
  funext x
  simp only [hp, hq]
  have pick (y : X) (e : Bool) : f (y,e) = (if e then f (y,true) else f (y,false)) := by
    cases e <;> rfl
  rw [pick x, pick (shift x v)]
  exact expand (a x) (b x) p q (f (x,false)) (f (x,true))
    (f (shift x v,false)) (f (shift x v,true))

/-- Two paired evaluations have a degree certificate using the charge
    of just one copy of the circuit. -/
theorem paired {g : Nat} {f : X → Bool} (h : Circuit X g f) (v : X) :
    Low (g+1) (fun x => f x && f (shift x v)) := by
  induction h with
  | @done Y inst a ha =>
    obtain ⟨p,hp⟩ := ha v
    have law : ∀ a p : Bool, (a && (a ^^ p)) = (a && !p) := by decide
    simp only [hp, law]
    exact (ha.scale (!p)).low
  | @gate Y inst a b n f ha hb _ ih =>
    obtain ⟨p,hp⟩ := ha v
    obtain ⟨q,hq⟩ := hb v
    have piece (d : Bool) : Low (n+2) (sumBit (term a b v p q d f)) := by
      have test := check_low ha.lift hb.lift Aff.last p q d
      exact ((ih (v,d)).mul test).sumBit.1
    rw [split hp hq f]
    exact (piece false).add (piece true)

#print axioms Paired.check_low
#print axioms Paired.paired
end Paired
