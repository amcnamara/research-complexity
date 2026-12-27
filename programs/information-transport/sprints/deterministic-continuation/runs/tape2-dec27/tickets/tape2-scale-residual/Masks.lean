import Loss

/-! A loss of h gates in a shared circuit, followed by many distinct
    legal continuations. All formulas below charge binary gates and NOT.
    The pinned SOURCE file defines the unrestricted trace model. -/
namespace Residual
open LateBlock
variable {α : Type} {P : Wire α → Prop} {B J : Wire α}

/-- Where the deleted bits only matter at their joint one-address, an
    actual trace for the original core gives a shorter trace for B. -/
theorem expose {t c : Nat} (nb : ¬ K B) (diff : B ≠ J)
    (orig : Realizes (inputs P (t+1)) (blocks B J (t+1)) c) :
    ∃ n, Realizes P B n ∧ n + (t+1) ≤ c := by
  induction t generalizing c with
  | zero =>
    obtain ⟨m, tr, len⟩ := firstLoss (bitSlice P false true) orig nb diff
    exact ⟨m,tr,len⟩
  | succ t ih =>
    obtain ⟨m, tr, len⟩ := strip nb diff orig
    obtain ⟨n, res, smaller⟩ := ih tr
    exact ⟨n, res, by omega⟩

/-- A conjunction of binary clauses can be appended without losing
    any existing wire. The initial accumulator is a free constant. -/
def check (l r : Nat → Wire α) (s : Nat) : Wire α :=
  fun x => ((List.range s).all fun i => l i x || r i x)

theorem appendClauses {xs} (tr : Trace P xs)
    {l r : Nat → Wire α} (hl : ∀ i, P (l i)) (hr : ∀ i, P (r i)) (s : Nat) :
    ∃ ys, Trace P ys ∧ Has P ys (check l r s) ∧
    (∀ v, Has P xs v → Has P ys v) ∧ ys.length = xs.length + 2*s := by
  induction s with
  | zero => exact ⟨xs, tr, .inl ⟨true,rfl⟩, fun _ hv => hv, rfl⟩
  | succ i ih =>
    obtain ⟨ys,ok,out,old,len⟩ := ih
    let u := gate .disj (l i) (r i)
    have o : Trace P (u::ys) :=
      .add ok (.inr (.inl (hl i))) (.inr (.inl (hr i))) (by simp)
    let v := gate .conj (check l r i) u
    have a : Trace P (v::u::ys) :=
      .add o (available out _) (.inr (.inr (by simp))) (by simp)
    have step : check l r (i+1) = v := by
      funext x
      simp [check, List.range_succ, v, u, gate]
    refine ⟨_, a, ?_, fun w hw => available (available (old w hw) _) _, ?_⟩
    · rw [step]
      exact .inr (.inr (by simp))
    · simp only [List.length_cons]
      omega

def masked (b y : Wire α) (l r : Nat → Wire α) (s : Nat) : Wire α :=
  fun x => b x && (!y x || check l r s x)

theorem insert {n : Nat} (base : Realizes P B n)
    {y : Wire α} (hy : P y) {l r : Nat → Wire α}
    (hl : ∀ i, P (l i)) (hr : ∀ i, P (r i)) (s : Nat) :
    Realizes P (masked B y l r s) (n+2*s+3) := by
  obtain ⟨xs,tr,out,rfl⟩ := base
  obtain ⟨ys,ok,m,old,len⟩ := appendClauses tr hl hr s
  let neg := gate .inv y y
  have yn : Trace P (neg::ys) :=
    .add ok (.inr (.inl hy)) (.inr (.inl hy)) (fun _ => rfl)
  let test := gate .disj neg (check l r s)
  have cond : Trace P (test::neg::ys) :=
    .add yn (.inr (.inr (by simp))) (available m _) (by simp)
  have final : Trace P (masked B y l r s::test::neg::ys) :=
    .add (o := .conj) (a := B) (b := test) cond (available (available (old _ out) _) _)
      (.inr (.inr (by simp))) (by simp)
  exact ⟨_, final, .inr (.inr (by simp)), by simp [len]⟩

/-- Apply the selected X inputs after the mask. -/
def attach (b : Wire α) : List (Wire α) → Wire α
  | [] => b
  | w::ws => fun x => attach b ws x && w x

theorem charge {n} (base : Realizes P B n) {ws : List (Wire α)}
    (legal : ∀ w ∈ ws, P w) : Realizes P (attach B ws) (n+ws.length) := by
  induction ws with
  | nil => exact base
  | cons w ws ih =>
    obtain ⟨xs,tr,out,len⟩ := ih (fun v h => legal v (by simp [h]))
    have ok : Trace P (attach B (w::ws)::xs) :=
      .add (o := .conj) (a := attach B ws) (b := w) tr out
        (.inr (.inl (legal w (by simp)))) (by simp)
    exact ⟨_,ok,.inr (.inr (by simp)),by simp [len, Nat.add_assoc]⟩

theorem count {h n c k s : Nat} (paid : n+h ≤ c) (fits : 2*s+2 ≤ h) :
    n+2*s+3+2*k ≤ c+2*k+1 := by omega

/-- The two completed words agree at every point outside the final
    y-block. This includes the first cut's matching payload. -/
theorem agree {x : α} {b y : Wire α} {l r : Nat → Wire α} {s : Nat}
    (off : y x = false ∨ b x = false) (ws : List (Wire α)) :
    attach (masked b y l r s) ws x = attach b ws x := by
  induction ws with
  | nil => rcases off with h | h <;> simp [attach, masked, h]
  | cons w ws ih => simp only [attach, ih]

/-- All selected bits are high. One low row bit and one high column bit
    in the final block read a single entry of the map. -/
theorem probe {x : α} {b y : Wire α} {l r : Nat → Wire α} {s i j : Nat}
    (hi : i < s) (hb : b x = true) (hy : y x = true)
    (row : ∀ z, z < s → l z x = decide (z ≠ i))
    (col : ∀ z, r z x = decide (z = j)) (f : Nat → Nat)
    (ws : List (Wire α)) (sel : ∀ w ∈ ws, w x = true) :
    attach (masked b y l (r ∘ f) s) ws x = true ↔ f i = j := by
  induction ws with
  | cons w ws ih =>
    simp only [attach, sel w (by simp), Bool.and_true]
    exact ih (fun v h => sel v (by simp [h]))
  | nil =>
    simp only [attach, masked, hb, hy, Bool.not_true, Bool.false_or,
      Bool.true_and, check, List.all_eq_true, List.mem_range, Function.comp_apply]
    constructor
    · intro all
      simpa [row i hi, col] using all i hi
    · intro hit z hz
      by_cases eq : z = i
      · subst z
        simp [col,hit]
      · simp [row z hz,eq]

#print axioms expose
#print axioms appendClauses
#print axioms insert
#print axioms charge
#print axioms count
#print axioms agree
#print axioms probe
end Residual
