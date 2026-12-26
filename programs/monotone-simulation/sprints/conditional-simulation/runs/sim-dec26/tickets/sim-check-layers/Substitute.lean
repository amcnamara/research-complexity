import Interval

/-!
Independent review of selected layers. Use check-lean.sh from the repository
root. The gate rules and weight are from sim-check-intervals at
3d7a447baf23e513efaeadef4132cf9cdee1e655. No lower bound is used.
-/
open Interval
namespace Selected
variable {X Y : Type} {A B : Store X}

/-- Bounding both the possible high edges at the low end and the missing
    edges at the high end reduces to one bound on induced pairs. -/
theorem third (v z : Nat) (hv : 256 ≤ v) (hz : 16*z ≤ 9*v) :
    3*(z*(z-1)) ≤ v*(v-1) := by
  have b := Nat.mul_le_mul hz (show 16*(z-1) ≤ 9*(v-1) by omega)
  rw [Nat.mul_mul_mul_comm, Nat.mul_mul_mul_comm 9] at b
  omega

/-- U is the number of original vertices, p their part count and a=k-p
    the size of the new clique. The two pair-count hypotheses are obtained
    by turning off or on all edges from the remaining vertices to that clique. -/
theorem capacity {v k U p a N b r F : Nat} (hv : 256 ≤ v) (hk : v ≤ 2*k)
    (odd : 2*k ≤ v+1) (size : 64*U ≤ v) (parts : p ≤ U) (ha : a+p = k)
    (len : 2*N = v*(v-1))
    (low : 2*(b+r) ≤ (a+U)*(a+U-1))
    (high : 2*N ≤ 2*(b+F) + (v-a)*(v-a-1)) :
    3*(b+r) ≤ N ∧ 2*N ≤ 3*(b+F) := by
  have := third v (a+U) hv (by omega)
  have := third v (v-a) hv (by omega)
  omega

/-- Substituting already available wires at the input preserves charges,
    also when those wires are used by several gates. -/
def Available (p : X → Y) (src : Store Y) (dst : Store X) : Prop :=
  ∀ ⦃u⦄, src u → dst (fun x => u (p x))

theorem compose {C D : Store Y} {s q : Nat} (g : Build C D s q)
    (p : X → Y) (ready : Available p C A) :
    ∃ B, Build A B s q ∧ Available p D B := by
  induction g generalizing A with
  | skip => exact ⟨_, .skip, ready⟩
  | seq _ _ left right =>
    obtain ⟨_, h, u⟩ := left ready
    obtain ⟨_, k, w⟩ := right u
    exact ⟨_, h.seq k, w⟩
  | andG h k =>
    refine ⟨_, .andG (ready h) (ready k), ?_⟩
    rintro _ (m | rfl)
    · exact .inl (ready m)
    · exact .inr rfl
  | orG h k =>
    refine ⟨_, .orG (ready h) (ready k), ?_⟩
    rintro _ (m | rfl)
    · exact .inl (ready m)
    · exact .inr rfl
  | notG h =>
    refine ⟨_, .notG (ready h), ?_⟩
    rintro _ (m | rfl)
    · exact .inl (ready m)
    · exact .inr rfl

open Classical in
noncomputable def addBit (w : X → Nat) (u : Wire X) (x : X) :=
  w x + if u x then 1 else 0

/-- Insert u from left to right in a decreasing list. After m comparators
    the carried bit is high exactly if u and all m old bits are high. -/
theorem insertRow (w : X → Nat) (u : Wire X) (m : Nat) (hu : A u)
    (row : ∀ i, 0 < i → i ≤ m → A (fun x => i ≤ w x)) :
    ∃ B, Build A B (2*m) 0 ∧ B (fun x => u x ∧ m ≤ w x) ∧
      ∀ i, 0 < i → i ≤ m → B (fun x => i ≤ addBit w u x) := by
  induction m with
  | zero =>
    refine ⟨A, .skip, by simpa using hu, ?_⟩
    intro i pos fits
    omega
  | succ m ih =>
    obtain ⟨_, g, c, prev⟩ := ih fun i pos fits => row i pos (by omega)
    have old := g.keep (row (m+1) (by omega) (by omega))
    have gates := (Build.andG c old).seq (Build.orG (.inl c) (.inl old))
    have step := g.seq gates
    rw [show 2*m+(1+1) = 2*(m+1) by omega] at step
    refine ⟨_, step, .inl (.inr ?_), ?_⟩
    · funext x
      apply propext
      constructor
      · exact fun h => ⟨⟨h.1, by omega⟩, h.2⟩
      · exact fun h => ⟨h.1.1, h.2⟩
    intro i pos fits
    by_cases eq : i = m+1
    · subst i
      refine .inr ?_
      funext x
      apply propext
      by_cases b : u x <;> simp [addBit, b] <;> omega
    · exact gates.keep (prev i pos (by omega))

theorem sortedCuts (bits : Nat → Wire X) (r : Nat) (given : ∀ i < r, A (bits i)) :
    ∃ B, Build A B (r*(r-1)) 0 ∧ ∀ j, 0 < j → j ≤ r →
      B (fun x => j ≤ weight bits r x) := by
  induction r with
  | zero =>
    refine ⟨A, .skip, ?_⟩
    intro j l h
    omega
  | succ r ih =>
    obtain ⟨_, b, prev⟩ := ih fun i hi => given i (by omega)
    obtain ⟨_, c, carry, out⟩ :=
      insertRow (weight bits r) (bits r) r (b.keep (given r (by omega))) prev
    have price : r*(r-1)+2*r = (r+1)*(r+1-1) := by
      rw [Nat.mul_sub, Nat.add_sub_cancel, Nat.succ_mul r r, Nat.mul_one]
      have le : r ≤ r*r := by
        cases r with
        | zero => exact Nat.le_refl _
        | succ m => rw [Nat.mul_succ]; omega
      omega
    have g := b.seq c
    rw [price] at g
    refine ⟨_, g, ?_⟩
    intro j pos fits
    by_cases e : j = r+1
    · subst j
      have eq : (fun x => r+1 ≤ weight bits (r+1) x) =
          (fun x => bits r x ∧ r ≤ weight bits r x) := by
        funext x
        apply propext
        have := weightBound bits r x
        by_cases h : bits r x <;> simp [weight, h] <;> omega
      rw [eq]
      exact carry
    · exact out j pos (by omega)

/-- A spare position first needed at index j is a single cut; it can
    occur many times at no extra cost. -/
private theorem first {P : Nat → Prop} (d : Nat) (someIndex : ∃ i < d, P i) :
    ∃ i < d, P i ∧ ∀ j < d, P j → i ≤ j := by
  induction d with
  | zero => obtain ⟨_, h, _⟩ := someIndex; omega
  | succ d ih =>
    by_cases e : ∃ i < d, P i
    · obtain ⟨i, hi, pi, h⟩ := ih e
      refine ⟨i, by omega, pi, fun j hj pj => ?_⟩
      by_cases eq : j = d
      · omega
      exact h j (by omega) pj
    · obtain ⟨i, hi, pi⟩ := someIndex
      refine ⟨i, hi, pi, fun j hj pj => ?_⟩
      by_cases lt : j < d
      · exact (e ⟨j, lt, pj⟩).elim
      omega

def extra (t : Nat → Nat) (l d : Nat) (w : X → Nat) (j : Nat) : Wire X :=
  fun x => ∃ i < d, j < t i ∧ l+i ≤ w x

theorem ready (w : X → Nat) (t : Nat → Nat) (l d j r : Nat) (fits : l+d ≤ r+1)
    (zero : A (fun _ => False)) (one : A (fun _ => True))
    (row : ∀ i, 0 < i → i ≤ r → A (fun x => i ≤ w x)) :
    A (extra t l d w j) := by
  by_cases used : ∃ i < d, j < t i
  · obtain ⟨i, hi, ti, e⟩ := first (P := fun i => j < t i) d used
    have eq : extra t l d w j = fun x => l+i ≤ w x := by
      funext x
      apply propext
      constructor
      · rintro ⟨u, hu, tu, yes⟩
        have := e u hu tu
        omega
      · exact fun m => ⟨i, hi, ti, m⟩
    rw [eq]
    by_cases z : l+i = 0
    · simpa [z] using one
    exact row _ (by omega) (by omega)
  · have eq : extra t l d w j = fun _ => False := by
      funext x
      apply propext
      constructor
      · rintro ⟨i, hi, ti, _⟩
        exact used ⟨i, hi, ti⟩
      · exact False.elim
    exact eq.symm ▸ zero

theorem unaryCount (z : Nat → Wire X) (x : X) (F t : Nat)
    (hx : ∀ j < F, z j x ↔ j < t) : weight z F x = min F t := by
  induction F with
  | zero => simp [weight]
  | succ F ih =>
    rw [weight, ih (fun j hj => hx j (by omega))]
    by_cases h : z F x
    · rw [if_pos h]
      have := (hx F (by omega)).mp h
      omega
    · rw [if_neg h]
      have := mt (hx F (by omega)).mpr h
      omega

def Packed (bits : Nat → Wire X) (r l d F b : Nat) (a : Nat → Nat)
    (z : Nat → Wire X) : Prop :=
  ∀ i < d, ∀ x, weight bits r x = l+i →
    b + weight bits r x + weight z F x = a i

theorem scattered (bits : Nat → Wire X) {r l d F b : Nat} {a : Nat → Nat}
    (fits : l+d ≤ r+1)
    (bounds : ∀ i < d, b+r ≤ a i ∧ a i ≤ b+F)
    (step : ∀ i, i+1 < d → a i < a (i+1)) :
    ∃ B z, Build (initial bits r) B (r*(r-1)) 0 ∧
      (∀ j < F, B (z j)) ∧ Packed bits r l d F b a z := by
  let t i := a i - (b+l+i)
  have mono (i k : Nat) (ik : i ≤ k) (hk : k < d) : t i ≤ t k := by
    induction k with
    | zero => simp [show i = 0 by omega]
    | succ k ih =>
      by_cases eq : i = k+1
      · simp [eq]
      have h := ih (by omega) (by omega)
      have := step k hk
      unfold t at *
      omega
  obtain ⟨B, g, row⟩ := sortedCuts (A := initial bits r) bits r
    (fun i hi => .inr (.inr ⟨i, hi, rfl⟩))
  let z := extra t l d (weight bits r)
  refine ⟨B, z, g, fun j _ => ready _ _ _ _ _ _ fits
    (g.keep (.inl rfl)) (g.keep (.inr (.inl rfl))) row, ?_⟩
  intro i hi x h
  have shape : ∀ j < F, z j x ↔ j < t i := by
    intro j _
    constructor
    · rintro ⟨k, _, yes, le⟩
      exact Nat.lt_of_lt_of_le yes (mono k i (by omega) hi)
    · exact fun m => ⟨i, hi, m, by omega⟩
  rw [unaryCount z x F (t i) shape]
  have := bounds i hi
  unfold t
  omega

theorem consecutive (bits : Nat → Wire X) {r l d F b : Nat} {a : Nat → Nat}
    (fits : l+d ≤ r+1)
    (bounds : ∀ i < d, b+r ≤ a i ∧ a i ≤ b+F)
    (run : ∀ i < d, a i = a 0 + i) :
    ∃ z, (∀ j < F, initial bits r (z j)) ∧ Packed bits r l d F b a z := by
  let t := a 0 - (b+l)
  let z := fun (j : Nat) (_ : X) => j < t
  refine ⟨z, ?_, ?_⟩
  · intro j _
    by_cases m : j < t
    · exact .inr (.inl (by funext; simp [z, m]))
    · exact .inl (by funext; simp [z, m])
  intro i hi x hx
  rw [unaryCount z x F t (fun _ _ => Iff.rfl), run i hi]
  have := bounds 0 (by omega)
  unfold t
  omega

/-- The concrete graph proof supplies this interface for every choice of
    the free wires z. In particular the count includes every source bit once. -/
structure Projection (bits : Nat → Wire X) (target : Nat → Wire Y)
    (r N b F : Nat) (f : Wire X) (T : Wire Y) where
  fill : (Nat → Wire X) → X → Y
  labels : ∀ z j, j < N →
    initial bits r (fun x => target j (fill z x)) ∨
    ∃ i < F, (fun x => target j (fill z x)) = z i
  count : ∀ z x, weight target N (fill z x) =
    b + weight bits r x + weight z F x
  answer : ∀ z x, T (fill z x) ↔ f x

def Agrees (bits : Nat → Wire X) (r l d s : Nat) (f : Wire X) : Prop :=
  ∃ C u, Build (initial bits r) C s 0 ∧ C u ∧
    ∀ i < d, ∀ x, weight bits r x = l+i → (u x ↔ f x)

variable {bits : Nat → Wire X} {target : Nat → Wire Y}
    {r N b F S l d : Nat} {f : Wire X} {T out : Wire Y}
    {D : Store Y} {a : Nat → Nat}

theorem applyPacked (P : Projection bits target r N b F f T)
    (g : Build (initial target N) D S 0) (use : D out)
    (correct : ∀ i < d, ∀ y, weight target N y = a i → (out y ↔ T y))
    {s : Nat} {z : Nat → Wire X} (pre : Build (initial bits r) B s 0)
    (wires : ∀ i < F, B (z i)) (place : Packed bits r l d F b a z) :
    Agrees bits r l d (S+s) f := by
  have avail : Available (P.fill z) (initial target N) B := by
    rintro _ (rfl | rfl | ⟨j, hj, rfl⟩)
    · exact pre.keep (.inl rfl)
    · exact pre.keep (.inr (.inl rfl))
    rcases P.labels z j hj with orig | ⟨i, hi, eq⟩
    · exact pre.keep orig
    · rw [eq]
      exact wires i hi
  obtain ⟨_, post, h⟩ := compose g (P.fill z) avail
  rw [Nat.add_comm S s]
  refine ⟨_, _, pre.seq post, h use, ?_⟩
  intro i hi x hx
  exact (correct i hi (P.fill z x) ((P.count z x).trans (place i hi x hx))).trans
    (P.answer z x)

theorem transfer (P : Projection bits target r N b F f T)
    (g : Build (initial target N) D S 0) (use : D out)
    (correct : ∀ i < d, ∀ y, weight target N y = a i → (out y ↔ T y))
    (fits : l+d ≤ r+1)
    (room : 3*(b+r) ≤ N ∧ 2*N ≤ 3*(b+F))
    (middle : ∀ i < d, N ≤ 3*a i ∧ 3*a i ≤ 2*N)
    (step : ∀ i, i+1 < d → a i < a (i+1)) :
    Agrees bits r l d (S+r*(r-1)) f ∧ S+r*(r-1) ≤ S+2*r*r ∧
    ((∀ i < d, a i = a 0 + i) → Agrees bits r l d S f) := by
  have bounds : ∀ i < d, b+r ≤ a i ∧ a i ≤ b+F := by
    intro i hi
    have := middle i hi
    omega
  obtain ⟨_, _, pre, wires, place⟩ := scattered bits fits bounds step
  refine ⟨applyPacked P g use correct pre wires place, ?_, fun run => ?_⟩
  · exact Nat.add_le_add_left (Nat.mul_le_mul (by omega) (by omega)) _
  · obtain ⟨_, w, p⟩ := consecutive bits fits bounds run
    exact applyPacked P g use correct .skip w p

#print axioms capacity
#print axioms sortedCuts
#print axioms compose
#print axioms transfer

end Selected
