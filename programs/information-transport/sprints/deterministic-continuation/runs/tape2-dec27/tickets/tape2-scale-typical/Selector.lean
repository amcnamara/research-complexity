import Loss

/-! Paid selector on existing wires. The natural number j denotes
    the last used index, so there are j+1 selected signals. -/
namespace Positive
open LateBlock
variable {α : Type} {P : Wire α → Prop} {xs : List (Wire α)}
  {u y z₁ z₂ z₃ : Wire α} {e w : Nat → Wire α}

def pick (e w : Nat → Wire α) : Nat → Wire α
  | 0 => gate .conj (e 0) (w 0)
  | j+1 => gate .disj (pick e w j) (gate .conj (e (j+1)) (w (j+1)))

theorem selector (tr : Trace P xs)
    (he : ∀ i, P (e i)) (hw : ∀ i, Has P xs (w i)) (j : Nat) :
    ∃ ys, Trace P ys ∧ Has P ys (pick e w j) ∧
      (∀ v, Has P xs v → Has P ys v) ∧ ys.length = xs.length + 2*j+1 := by
  induction j with
  | zero =>
    have ok : Trace P (pick e w 0 :: xs) :=
      .add (o := .conj) tr (.inr (.inl (he 0))) (hw 0) (by simp)
    exact ⟨_,ok,.inr (.inr (by simp)),fun _ h => available h _,by simp⟩
  | succ j ih =>
    obtain ⟨ys,ok,o,old,len⟩ := ih
    let a := gate .conj (e (j+1)) (w (j+1))
    have t : Trace P (a :: ys) :=
      .add ok (.inr (.inl (he _))) (old _ (hw _)) (by simp)
    have r : Trace P (pick e w (j+1) :: a :: ys) :=
      .add (o := .disj) (a := pick e w j) (b := a) t
        (available o _) (.inr (.inr (by simp))) (by simp)
    refine ⟨_,r,.inr (.inr (by simp)),fun _ h => available (available (old _ h) _) _,?_⟩
    simp only [List.length_cons]
    omega

def wrap (u y z₁ z₂ z₃ h : Wire α) : Wire α :=
  fun x => u x && (!y x || (h x && z₁ x && z₂ x && z₃ x))

theorem appendGuard (tr : Trace P xs) (hu : Has P xs u)
    (hy : P y) (hz₁ : P z₁) (hz₂ : P z₂) (hz₃ : P z₃)
    {h : Wire α} (hh : Has P xs h) :
    Realizes P (wrap u y z₁ z₂ z₃ h) (xs.length+6) := by
  let l := gate .conj h z₁
  let m := gate .conj l z₂
  let n := gate .conj m z₃
  let a := gate .inv y y
  let d := gate .disj a n
  have t₁ : Trace P (l::xs) := .add tr hh (.inr (.inl hz₁)) (by simp)
  have t₂ : Trace P (m::l::xs) :=
    .add t₁ (.inr (.inr (by simp))) (.inr (.inl hz₂)) (by simp)
  have t₃ : Trace P (n::m::l::xs) :=
    .add t₂ (.inr (.inr (by simp))) (.inr (.inl hz₃)) (by simp)
  have t₄ : Trace P (a::n::m::l::xs) :=
    .add t₃ (.inr (.inl hy)) (.inr (.inl hy)) (by simp)
  have t₅ : Trace P (d::a::n::m::l::xs) :=
    .add t₄ (.inr (.inr (by simp))) (.inr (.inr (by simp))) (by simp)
  have t₆ : Trace P (gate .conj u d::d::a::n::m::l::xs) :=
    .add t₅ (available (available (available (available (available hu _) _) _) _) _)
      (.inr (.inr (by simp))) (by simp)
  exact ⟨_, t₆, .inr (.inr (List.mem_cons_self ..)), by simp⟩

def attach (u : Wire α) : List (Wire α) → Wire α
  | [] => u
  | v :: vs => gate .conj (attach u vs) v

theorem attachCost {n : Nat} (base : Realizes P u n)
    {vs : List (Wire α)} (ok : ∀ v ∈ vs, P v) :
    Realizes P (attach u vs) (n+vs.length) := by
  induction vs with
  | nil => exact base
  | cons v vs ih =>
    obtain ⟨ys,tr,out,len⟩ := ih (fun w hw => ok w (by simp [hw]))
    have t : Trace P (attach u (v::vs)::ys) :=
      .add (o := .conj) (a := attach u vs) (b := v) tr out
        (.inr (.inl (ok v (by simp)))) (by simp)
    exact ⟨_,t,.inr (.inr (by simp)),by simp [len,Nat.add_assoc]⟩

theorem total (tr : Trace P xs) (hu : Has P xs u)
    (hy : P y) (hz₁ : P z₁) (hz₂ : P z₂) (hz₃ : P z₃)
    (he : ∀ i, P (e i)) (hw : ∀ i, Has P xs (w i)) (j : Nat)
    {vs : List (Wire α)} (ok : ∀ v ∈ vs, P v) {c : Nat}
    (bound : xs.length + 2*(j+1)+4 ≤ c) :
    ∃ n, Realizes P (attach (wrap u y z₁ z₂ z₃ (pick e w j)) vs) n ∧
      n ≤ c + vs.length + 1 := by
  obtain ⟨ys,t,out,old,len⟩ := selector tr he hw j
  exact ⟨_,attachCost (appendGuard t (old _ hu) hy hz₁ hz₂ hz₃ out) ok,by omega⟩

theorem preserved (vs : List (Wire α)) {h : Wire α} {x : α}
    (off : y x = false ∨ u x = false ∨ z₁ x = false ∨ z₂ x = false ∨ z₃ x = false) :
    attach (wrap u y z₁ z₂ z₃ h) vs x = attach (fun t => u t && !y t) vs x := by
  induction vs with
  | nil => rcases off with a|a|a|a|a <;> simp [attach,wrap,a]
  | cons v vs ih => simp only [attach,gate,ih]

theorem hot {x : α} {i : Nat} (j : Nat) (one : ∀ l, l ≤ j → e l x = decide (l = i)) :
    pick e w j x = (decide (i ≤ j) && w i x) := by
  induction j with
  | zero =>
    by_cases h : i = 0
    · subst i
      simp [pick,gate,one]
    · simp [pick,gate,one,h,Ne.symm h]
  | succ j ih =>
    have old := ih (fun l hl => one l (by omega))
    by_cases h : i = j+1
    · subst i
      simp [pick,gate,one,old]
    · have h' : i ≤ j+1 ↔ i ≤ j := by omega
      simp [pick,gate,one,old,Ne.symm h,h']

theorem probe {x : α} {i j : Nat} (ij : i ≤ j) (one : ∀ l, l ≤ j → e l x = decide (l = i))
    (on : u x = true ∧ y x = true ∧ z₁ x = true ∧ z₂ x = true ∧ z₃ x = true)
    (vs : List (Wire α)) (sel : ∀ v ∈ vs, v x = true) :
    attach (wrap u y z₁ z₂ z₃ (pick e w j)) vs x = w i x := by
  induction vs with
  | nil =>
    obtain ⟨a,b,c,d,f⟩ := on
    simp [attach,wrap,a,b,c,d,f,hot j one,ij]
  | cons v vs ih =>
    simp only [attach,gate,sel v (by simp),Bool.and_true]
    exact ih (fun l h => sel l (by simp [h]))

#print axioms Positive.total
#print axioms Positive.preserved
#print axioms Positive.probe
end Positive
