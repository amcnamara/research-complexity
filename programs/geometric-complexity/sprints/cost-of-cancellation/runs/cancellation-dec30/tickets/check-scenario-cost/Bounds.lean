import Gates
import Orders
import Threshold

/- Combine the two restrictions. No circuit or cost is duplicated over
   activations. The geometry is supplied as finite lists of linear forms. -/
open Finset
noncomputable section
namespace Scenario

variable {E X : Type} [AddCommGroup E] [Module ℝ E] [AddCommGroup X] [Module ℝ X]

private theorem envelope (S : Finset (E →ₗ[ℝ] ℝ)) (ne : S.Nonempty) :
    ∃ h, Supports S h := by
  classical
  choose l hl hm using fun x : E => S.exists_max_image (fun a => a x) ne
  exact ⟨fun x => l x x, fun x => ⟨hm x, l x, hl x, rfl⟩⟩

/-- A scalar problem on its promised domain. Cost is charged against
    every extension off the domain. -/
def Requires (D : Set X) (ans : X → ℝ) (A : ℕ) : Prop :=
  ∀ f k, Uses f k → (∀ x ∈ D, f x = ans x) → A ≤ k

theorem reserve {I : Type} [Fintype I] {G A : ℕ}
    {D : Set X} (hne : D.Nonempty) {ans : X → ℝ} (hard : Requires D ans A)
    (cut : X →ᵃ[ℝ] E) (test : I → E)
    {S : Finset (E →ₗ[ℝ] ℝ)} {h : E → ℝ} (price : Supports S h) (graph : Uses h G)
    (bound : ∀ l ∈ S, ∀ y ∈ D, l (cut y) ≤ ans y)
    (nonpos : ∀ i, ∀ l ∈ S, l (test i) ≤ 0)
    (survive : ∀ y ∈ D, ∃ l ∈ S, l (cut y) = ans y ∧ ∀ i, l (test i) = 0)
    (sep : ∀ i j, i ≠ j → ∃ l ∈ S, l (test i) = 0 ∧ l (test j) < 0) :
    A ≤ G ∧ Fintype.card I ≤ ∑ j ∈ range (G+1-A), 2^j * G.choose j := by
  classical
  obtain ⟨y₀, hy₀⟩ := hne
  obtain ⟨l₀, hl₀, _, contact⟩ := survive y₀ hy₀
  let U := fun i => S.filter fun l => l (test i) = 0
  have all (i : I) : (U i).Nonempty :=
    ⟨l₀, mem_filter.mpr ⟨hl₀, contact i⟩⟩
  choose g hg using fun i => envelope (U i) (all i)
  have zero (i : I) : h (test i) = 0 := by
    obtain ⟨l, hl, eq⟩ := (price (test i)).2
    exact le_antisymm (eq ▸ nonpos i l hl) ((contact i).symm.le.trans ((price _).1 _ hl₀))
  have deriv (i : I) : Along h (test i) (g i) :=
    expose price (hg i) (fun l => by rw [zero]; exact mem_filter)
  have inj : Function.Injective g := by
    intro i j eq
    by_contra ne
    obtain ⟨l, hl, hi, hj⟩ := sep i j ne
    have lo := (hg i (-test j)).1 l (mem_filter.mpr ⟨hl, hi⟩)
    obtain ⟨a, ha, he⟩ := (hg j (-test j)).2
    have hz : a (test j) = 0 := (mem_filter.mp ha).2
    rw [eq, ← he, map_neg, map_neg, hz, neg_zero] at lo
    exact (not_le.mpr hj) (neg_nonpos.mp lo)
  constructor
  · apply hard _ _ (Uses.wire cut graph)
    intro y hy
    obtain ⟨l, hl, he, _⟩ := survive y hy
    obtain ⟨a, ha, eq⟩ := (price (cut y)).2
    exact le_antisymm (eq ▸ bound a ha y hy) (he.symm.le.trans ((price _).1 _ hl))
  · apply charge graph test g deriv inj
    intro i k u
    apply hard _ _ (Uses.wire cut u)
    intro y hy
    obtain ⟨l, hl, he, hc⟩ := survive y hy
    obtain ⟨a, ha, eq⟩ := (hg i (cut y)).2
    have hu : l ∈ U i := mem_filter.mpr ⟨hl, hc i⟩
    exact le_antisymm (eq ▸ bound a (mem_filter.mp ha).1 y hy)
      (he.symm.le.trans ((hg i _).1 _ hu))

structure Data (I J K : Type) where
  s : I → J → ℝ
  t : I → J → ℝ
  c : I → ℝ
  d : K → ℝ

structure Readings (I J K : Type) where
  mass : I → ℝ
  right : I → J → ℝ
  joint : K → ℝ

section Right
variable {I J K : Type} [Fintype I] [Fintype J] [Fintype K] (u v : K → J)

/-- K indexes the directed arcs. Opposite arcs read the same pair coordinate. -/
def testValue (a : Data I J K) (g : Readings I J K) : ℝ :=
  (∑ i, (g.mass i * (a.c i - ∑ j, a.s i j) +
    ∑ j, (a.s i j - a.t i j - outflow u a.d j) * g.right i j)) +
    ∑ e, a.d e * g.joint e

def permitted (g : Readings I J K) : Prop :=
  (∀ i, 0 ≤ g.mass i) ∧ (∑ i, g.mass i) = 1 ∧
  (∀ i j, 0 ≤ g.right i j ∧ g.right i j ≤ g.mass i) ∧
  ∀ e, g.joint e ≤ ∑ i, min (g.right i (u e)) (g.right i (v e))

def optimum (a : Data I J K) (B : ℝ) : Prop :=
  (∀ e, 0 ≤ a.d e) ∧
  (∀ i z, bits z → score u v a.d (a.s i) (a.t i) (a.c i) z ≤ B) ∧
  ∃ i z, bits z ∧ score u v a.d (a.s i) (a.t i) (a.c i) z = B

theorem test_le {a : Data I J K} {B : ℝ} {g : Readings I J K}
    (hg : permitted u v g) (hb : optimum u v a B) :
    testValue u a g ≤ B := by
  obtain ⟨hp, ht, box, hmin⟩ := hg
  unfold testValue
  refine simultaneous u v a.d (fun i j => a.s i j - a.t i j - outflow u a.d j)
    (fun i => a.c i - ∑ j, a.s i j) g.mass g.right g.joint hb.1 hp ht box hmin B ?_
  intro i z hz
  rw [← directed u v a.d (a.s i) (a.t i) (a.c i) z hz]
  exact hb.2.1 i z hz

variable [DecidableEq I]

def readWord (i : I) (z : J → ℝ) : Readings I J K :=
  ⟨fun l => if l = i then 1 else 0, fun l j => if l = i then z j else 0,
    fun e => z (u e) * z (v e)⟩

theorem test_eq (a : Data I J K) (i : I) (z : J → ℝ) (h : bits z) :
    testValue u a (readWord u v i z) = score u v a.d (a.s i) (a.t i) (a.c i) z := by
  rw [directed _ _ _ _ _ _ _ h]
  unfold testValue
  rw [sum_eq_single i]
  · simp only [readWord, if_true, one_mul, value, binary_min (h _) (h _), add_assoc]
  · intro l _ ne
    simp [readWord, ne]
  · simp

end Right

variable {n m : ℕ} {K : Type} [Fintype K]
local notation "I₀" => Selectors (n+1) m
local notation "J₀" => Fin (n+1)
local notation "C₀" => Choices (n+1) m

/-- Lower direction and residual count. The interface supplies primary
    maximizers, the two linear evaluations and the two kinds of words.
    The upper direction uses a separate constructed polytope. -/
theorem lower_and_count {G A : ℕ} (mate : Fin m → J₀)
    {S F : Finset (E →ₗ[ℝ] ℝ)} {f h : E → ℝ} {p : E}
    (graph : Uses f G) (body : Supports S f) (face : Supports F h)
    (active : ∀ l, l ∈ F ↔ l ∈ S ∧ l p = f p)
    {D : Set X} (hne : D.Nonempty) {ans : X → ℝ} (hard : Requires D ans A)
    (u v : K → J₀) (a : X → Data I₀ J₀ K) (goal : ∀ y ∈ D, optimum u v (a y) (ans y))
    (cut : X →ᵃ[ℝ] E) (readout : (E →ₗ[ℝ] ℝ) → Readings I₀ J₀ K)
    (allow : ∀ l ∈ F, permitted u v (readout l))
    (evalCut : ∀ l ∈ F, ∀ y ∈ D, l (cut y) = testValue u (a y) (readout l))
    (ord : C₀ → E)
    (left : (E →ₗ[ℝ] ℝ) → I₀ → J₀ → ℝ) (pair : (E →ₗ[ℝ] ℝ) → J₀ → J₀ → ℝ)
    (ov : ∀ l ∈ F, overlap (left l) (pair l))
    (evalOrd : ∀ l ∈ F, ∀ k, l (ord k) = orderScore (ranks mate k) (left l) (pair l))
    (rightWord : ∀ i z, bits z → ∃ l ∈ F,
      readout l = readWord u v i z ∧ ∀ k, l (ord k) = 0)
    (fullWord : ∀ k i j, let z := initial (ranks mate k i) j; ∃ l ∈ F, left l = chosen i z ∧ pair l = pairs z) :
    A ≤ G ∧ (n+1).factorial^(n+1-m) * n.factorial^m ≤
      ∑ j ∈ range (G+1-A), 2^j * G.choose j := by
  have ph := restrict graph (expose body face active)
  have size : Fintype.card C₀ = (n+1).factorial^(n+1-m) * n.factorial^m := number (n+1) m
  rw [← size]
  apply reserve hne hard cut ord face ph
  · intro l hl y hy
    rw [evalCut l hl _ hy]
    exact test_le u v (allow l hl) (goal _ hy)
  · intro k l hl
    rw [evalOrd l hl]
    exact order_le _ _ _ (ov _ hl)
  · intro y hy
    obtain ⟨i, z, hz, he⟩ := (goal y hy).2.2
    obtain ⟨l, hl, hv, hw⟩ := rightWord i z hz
    refine ⟨l, hl, ?_, hw⟩
    rw [evalCut l hl y hy, hv, test_eq u v _ i z hz, he]
  · intro k k' ne
    obtain ⟨i, j, h₁, h₂⟩ := distinguish ((ranks_injective mate).ne ne)
    obtain ⟨l, hl, hx, hy⟩ := fullWord k i j
    refine ⟨l, hl, ?_⟩
    rw [evalOrd l hl k, evalOrd l hl k', hx, hy]
    exact ⟨h₁, h₂⟩

#print axioms lower_and_count

#print axioms reserve

end Scenario
end
