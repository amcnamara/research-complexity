import Std

/- Each entry at a crossing has a first-arrival coefficient and the mass of
   its ensuing kernel in the large and small intervals. Use common units D
   for all probabilities. The two fields describe the same kernel. -/
namespace Active

structure Entry where
  coeff : Nat
  outer : Nat
  inner : Nat

def total (f : Entry → Nat) : List Entry → Nat
  | [] => 0
  | e::es => f e + total f es

def mass (f : Entry → Nat) (es : List Entry) : Nat :=
  total (fun e => e.coeff * f e) es

def count (s : Nat) (f : Entry → Nat) : List Entry → Nat
  | [] => 0
  | e::es => (if s < f e then 1 else 0) + count s f es

open Entry

def Nested (D : Nat) (es : List Entry) :=
  ∀ e ∈ es, e.inner ≤ e.outer ∧ e.outer ≤ D

theorem mono (h : Nested D es) :
    count s inner es ≤ count s outer es := by
  induction es with
  | nil => simp [count]
  | cons e es ih =>
    have a := (h e (by simp)).1
    have i := ih fun x hx => h x (by simp [hx])
    simp only [count]
    split <;> split <;> omega

/-- No decrease in active count forces a quantitative lower bound on
    the incoming mass of the smaller interval. -/
theorem noLoss (h : Nested D es) (keep : count s outer es ≤ count s inner es) :
    s * mass outer es ≤ s*s * total coeff es + D * mass inner es := by
  induction es with
  | nil => simp [total, mass]
  | cons e es ih =>
    obtain ⟨a,b⟩ := h e (by simp)
    have sub : Nested D es := fun x hx => h x (by simp [hx])
    have m := mono (s := s) sub
    simp only [count] at keep
    have implies : s < e.outer → s < e.inner := by
      split at keep <;> split at keep <;> omega
    have rest : count s outer es ≤ count s inner es := by
      split at keep <;> split at keep <;> omega
    have main : s * e.outer ≤ s*s + D * e.inner := by
      by_cases big : s < e.outer
      · have := Nat.mul_le_mul (Nat.le_of_lt (implies big)) b
        rw [Nat.mul_comm e.inner D] at this
        omega
      · have := Nat.mul_le_mul_left s (Nat.le_of_not_gt big)
        omega
    have one : s * (e.coeff * e.outer) ≤ s * s * e.coeff + D * (e.coeff * e.inner) := by
      calc
        _ = e.coeff * (s * e.outer) := by ac_rfl
        _ ≤ e.coeff * (s*s + D * e.inner) := Nat.mul_le_mul_left _ main
        _ = _ := by rw [Nat.mul_add]; ac_rfl
    specialize ih sub rest
    simp only [mass, total, Nat.mul_add] at ih ⊢
    omega

/-- A witness of mass > 2s/D crossing the cut and at most (s/D)^2
    mass in the piece forces one crossing label to drop out. -/
theorem drop (h : Nested D es) (norm : total coeff es ≤ D) (pos : 0 < s)
    (far : 2*s*D < mass outer es) (small : mass inner es ≤ s*s) :
    count s inner es < count s outer es := by
  by_cases yes : count s inner es < count s outer es
  · exact yes
  have low := noLoss h (Nat.le_of_not_gt yes)
  have high := Nat.mul_lt_mul_of_pos_left far pos
  have top := Nat.add_le_add (Nat.mul_le_mul_left (s*s) norm) (Nat.mul_le_mul_left D small)
  have eq : s * (2*s*D) = s*s*D + D*(s*s) := by
    calc
      _ = 2 * (s*s*D) := by ac_rfl
      _ = _ := by rw [Nat.two_mul, Nat.mul_comm D]
  omega

#print axioms mono
#print axioms noLoss
#print axioms drop

end Active

/- A fixed history is expanded BEFORE sampling the positions. A key is
   the physical gap, its arrival mode and local advance count. -/
namespace Split

structure Key where
  left : Int
  right : Int
  mode : Nat
  consumed : Nat
  deriving DecidableEq

structure Need where
  key : Key
  site : Int

def Contains (k : Key) (x : Int) := k.left < x ∧ x < k.right

/- This ignores other marks made between sample uses, which only restrict
   subsequent gaps further. -/
inductive Legal : List Need → Prop
  | empty : Legal []
  | split {e : Need} {es : List Need} (inside : Contains e.key e.site)
      (old : ∀ b ∈ es, ¬ Contains b.key e.site) (tail : Legal es) :
      Legal (e::es)

abbrev Table := Key → Int
abbrev Laws := Key → List Int

def put (t : Table) (k : Key) (y : Int) : Table :=
  fun i => if i = k then y else t i

def mass (p : Laws) (t : Table) : List Need → Nat
  | [] => 1
  | e::es => (if t e.key = e.site then (p e.key).length else 0) * mass p t es

def counts (p : Laws) : List Need → Nat
  | [] => 1
  | e::es => (p e.key).count e.site * counts p es

def volume (p : Laws) : List Need → Nat
  | [] => 1
  | e::es => (p e.key).length * volume p es

def sumOver (xs : List Int) (f : Int → Nat) : Nat := (xs.map f).sum

def integrate (p : Laws) : List Need → (Table → Nat) → Table → Nat
  | [], f, t => f t
  | e::es, f, t =>
    integrate p es (fun z => sumOver (p e.key) (fun y => f (put z e.key y))) t

theorem factor (c : Nat) (xs : List Int) (f : Int → Nat) :
    sumOver xs (fun x => c * f x) = c * sumOver xs f := by
  induction xs with
  | nil => simp [sumOver]
  | cons x xs ih =>
    simp only [sumOver, List.map_cons, List.sum_cons, Nat.mul_add] at ih ⊢
    rw [ih]

theorem scale (p : Laws) (es : List Need) (f : Table → Nat) (t : Table) (c : Nat) :
    integrate p es (fun z => c * f z) t = c * integrate p es f t := by
  induction es generalizing f with
  | nil => rfl
  | cons e es ih =>
    simp only [integrate, factor]
    exact ih _

theorem unchanged (p : Laws) (t : Table) (y : Int)
    (fresh : ∀ b ∈ es, b.key ≠ k) :
    mass p (put t k y) es = mass p t es := by
  induction es with
  | nil => rfl
  | cons e es ih =>
    have a := fresh e (by simp)
    have l := ih (fun b hb => fresh b (by simp [hb]))
    simp only [mass, l, put, if_neg a]

theorem onOne (xs : List Int) (x : Int) (v n : Nat) :
    sumOver xs (fun y => (if y = x then n else 0) * v) = (xs.count x * n) * v := by
  induction xs with
  | nil => simp [sumOver]
  | cons y ys ih =>
    by_cases a : y = x
    · subst y
      simp [sumOver, Nat.add_mul] at ih ⊢
      omega
    simp [sumOver, a] at ih ⊢
    exact ih

/-- For rational proposals represented by multisets, the sum over all joint
    draws of the path indicator times all proposal denominators equals
    product of the required multiplicities times the joint sample count.
    Divide by the nonzero counts and the volume for unbiased weighting. -/
theorem preservation (p : Laws) (t : Table) (legal : Legal es) :
    integrate p es (fun z => mass p z es) t = counts p es * volume p es := by
  induction legal with
  | empty => simp [integrate, mass, volume, counts]
  | @split e es inside old _ ih =>
    have fresh : ∀ b ∈ es, b.key ≠ e.key := by
      intro b m eq
      apply old b m
      rwa [eq]
    have one (z : Table) :
        sumOver (p e.key) (fun y => mass p (put z e.key y) (e::es)) =
          ((p e.key).count e.site * (p e.key).length) * mass p z es := by
      simp only [mass, unchanged p z _ fresh]
      simp only [put, ↓reduceIte]
      exact onOne _ _ _ _
    simp only [integrate, one, scale, counts, volume]
    rw [ih]
    ac_rfl

#print axioms preservation

end Split
