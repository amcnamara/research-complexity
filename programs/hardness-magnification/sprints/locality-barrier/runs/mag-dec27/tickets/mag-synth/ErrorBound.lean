import Std

/-!
Integer counts for the two-flip sphere argument. The lists of seeds and
probes allow repetitions. The gate argument uses a single common seed.
-/
namespace ErrorBound

variable {S A : Type}

def mass (L : List S) (f : S → Nat) := (L.map f).sum

private theorem constMass (L : List S) (a : Nat) :
    mass L (fun _ => a) = L.length * a := by
  induction L <;> simp_all [mass, Nat.succ_mul, Nat.add_comm]

private theorem add (L : List S) (f g : S → Nat) :
    mass L (fun x => f x + g x) = mass L f + mass L g := by
  induction L <;> simp_all [mass] <;> omega

private theorem scale (L : List S) (a : Nat) (f : S → Nat) :
    mass L (fun x => a * f x) = a * mass L f := by
  induction L <;> simp_all [mass, Nat.mul_add]

private theorem mono (L : List S) (f g : S → Nat) (h : ∀ s ∈ L, f s ≤ g s) :
    mass L f ≤ mass L g := by
  induction L with
  | nil => simp [mass]
  | cons s L ih =>
    exact Nat.add_le_add (h s (by simp)) (ih (fun t ht => h t (by simp [ht])))

private theorem swap (L : List S) (T : List A) (f : S → A → Nat) :
    mass L (fun s => mass T (f s)) = mass T (fun x => mass L (fun s => f s x)) := by
  induction L with
  | nil => simpa [mass] using (constMass T 0).symm
  | cons s L ih =>
    change mass T (f s) + mass L (fun t => mass T (f t)) =
      mass T (fun a => f s a + mass L (fun t => f t a))
    rw [add, ih]

def flag (b : Bool) : Nat := if b then 1 else 0

/-- The bound at one center. R is the minimum count of NO neighbors
in the sphere portion left by a certificate with too many free bits.
The false-positive mass input follows by summing the pointwise errors
and comparing the cardinalities of the sphere and that portion. -/
theorem sphere (L : List S) (bad reject : S → Bool) (falseCount : S → Nat)
    (R : Nat) (pos : 0 < R)
    (localTest : ∀ s ∈ L, bad s = true → reject s = false → R ≤ falseCount s)
    (yes : 128 * mass L (fun s => flag (reject s)) ≤ L.length)
    (no : 512 * mass L falseCount ≤ R * L.length) :
    512 * mass L (fun s => flag (bad s)) ≤ 5 * L.length := by
  have h := mono L (fun s => R * flag (bad s))
    (fun s => R * flag (reject s) + falseCount s) (by
      intro s hs
      have t := localTest s hs
      cases b : bad s <;> cases r : reject s <;> simp [flag, b, r] at t ⊢ <;> omega)
  rw [scale, add, scale] at h
  have hy := Nat.mul_le_mul_left R yes
  rw [Nat.mul_left_comm R 128] at hy
  apply Nat.le_of_mul_le_mul_left _ pos
  rw [Nat.mul_left_comm R 512, Nat.mul_left_comm R 5]
  omega

/-- The exceptional mass accounts for short parity subsets. Use all
of the other pointwise estimates before selecting a seed. -/
theorem commonSeed (L : List S) (T : List A) (nz : 0 < L.length) (nt : 0 < T.length)
    (bad0 bad1 : S → Bool) (bad : S → A → Bool) (rare : A → Bool)
    (c0 : 512 * mass L (fun s => flag (bad0 s)) ≤ 5 * L.length)
    (c1 : 512 * mass L (fun s => flag (bad1 s)) ≤ 5 * L.length)
    (few : 4096 * mass T (fun a => flag (rare a)) ≤ 13 * T.length)
    (pointwise : ∀ a ∈ T, rare a = false →
      512 * mass L (fun s => flag (bad s a)) ≤ 5 * L.length) :
    ∃ s ∈ L, bad0 s = false ∧ bad1 s = false ∧
      64 * mass T (fun a => flag (bad s a)) ≤ T.length := by
  have h := mono T (fun a => 512 * mass L (fun s => flag (bad s a)))
    (fun a => 5 * L.length + (512 * L.length) * flag (rare a)) (by
      intro a ha
      cases e : rare a with
      | false => simpa [flag, e] using pointwise a ha e
      | true =>
        have bound := mono L (fun s => flag (bad s a)) (fun _ => 1)
          (by intro s _; simp [flag]; split <;> omega)
        rw [constMass, Nat.mul_one] at bound
        simp only [e, show flag true = 1 from rfl, Nat.mul_one]
        omega)
  rw [scale, add, constMass, scale, ← swap L T (fun s a => flag (bad s a))] at h
  have f := Nat.mul_le_mul_left L.length few
  rw [Nat.mul_left_comm L.length 4096, Nat.mul_left_comm L.length 13] at f
  rw [Nat.mul_left_comm T.length 5, Nat.mul_comm T.length L.length,
      Nat.mul_assoc 512] at h
  apply Classical.byContradiction
  intro no
  have tooMany := mono L (fun _ => T.length)
    (fun s => T.length * flag (bad0 s) + T.length * flag (bad1 s) +
      64 * mass T (fun a => flag (bad s a))) (by
      intro s hs
      have t := fun e0 e1 hbad => no ⟨s, hs, e0, e1, hbad⟩
      cases e0 : bad0 s <;> cases e1 : bad1 s <;>
        simp [flag, e0, e1] at t ⊢ <;> omega)
  rw [constMass, add, add, scale, scale, scale] at tooMany
  have a := Nat.mul_le_mul_left T.length c0
  have b := Nat.mul_le_mul_left T.length c1
  rw [Nat.mul_left_comm T.length 512, Nat.mul_left_comm T.length 5,
      Nat.mul_comm T.length L.length] at a b
  have := Nat.mul_pos nz nt
  omega

theorem gateCount {N m g δ : Nat} (big : 2^48 ≤ N) (dim : 8192*m = N)
    (corners : δ + 2*N ≤ g+1 + 2*m)
    (pins : 63*N ≤ 63*m + 64*(6*m + 84*δ) + 56*N) : 2001*N ≤ 1000*g := by
  omega

#print axioms sphere
#print axioms commonSeed
#print axioms gateCount
end ErrorBound
