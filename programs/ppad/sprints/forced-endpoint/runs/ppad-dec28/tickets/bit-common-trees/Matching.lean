import Mathlib.Data.Fintype.Pi

/- Mutual edges of the two-bit tag construction. In the application π routes
   paired data to physical payload slots. The edge proof only needs bijectivity. -/
namespace MatchedEndpoint

inductive Tag where
  | start | middle | red | unused
  deriving DecidableEq

open Tag

abbrev Word (n : ℕ) := Fin n → Bool
abbrev Payload (n : ℕ) := Word n × Word n
abbrev Vertex (n : ℕ) := Tag × Payload n

variable {n : ℕ}

def zeroWord : Word n := fun _ => false
def blank : Payload n := (zeroWord, zeroWord)
def erase (g x : Word n) : Word n := fun i => (!g i) && x i
def readPair (p : Payload n) : Payload n := (fun i => xor (p.1 i) (p.2 i), zeroWord)

variable (π : Payload n ≃ Payload n) (x y : Word n)

def S : Vertex n → Vertex n
  | (start, p) => (middle, π (p.1, p.1))
  | (middle, p) => (red, π (erase p.1 x, erase p.1 y))
  | (red, p) => (start, π (p.1, p.1))
  | (unused, p) => (start, π (erase p.1 x, erase p.1 y))

def P (v : Vertex n) : Vertex n :=
  (if v.1 = red then middle else start, readPair (π.symm v.2))

theorem guards (g b : Word n) :
    readPair (erase g x, erase g y) = (g,b) ↔
      x = y ∧ g = zeroWord ∧ b = zeroWord := by
  constructor
  · intro he
    have hg := congrArg Prod.fst he
    have hb := congrArg Prod.snd he
    refine ⟨?_, ?_, hb.symm⟩
    · funext i
      have hi : xor ((!g i) && x i) ((!g i) && y i) = g i := congrFun hg i
      cases h : g i <;> cases hx : x i <;> cases hy : y i <;> simp_all
    · funext i
      have hi : xor ((!g i) && x i) ((!g i) && y i) = g i := congrFun hg i
      cases h : g i <;> simp_all [zeroWord]
  · rintro ⟨rfl,rfl,rfl⟩
    simp [readPair, erase, zeroWord]
    rfl

/-- Only the source and possibly the blank middle vertex have a mutual successor. -/
theorem outgoing (v : Vertex n) :
    P π (S π x y v) = v ↔
      v = (start, blank) ∨ (x = y ∧ v = (middle, blank)) := by
  rcases v with ⟨t, g, b⟩
  cases t with
  | middle =>
    simpa [P, S, blank] using guards x y g b
  | _ => simp [P, S, readPair, blank, zeroWord, eq_comm] <;> intros <;> rfl

theorem source (hπ : π blank = blank) :
    P π (start, blank) = (start, blank) ∧
    S π x y (start, blank) = (middle, blank) ∧
    P π (S π x y (start, blank)) = (start, blank) := by
  have hi := π.symm_apply_apply blank
  rw [hπ] at hi
  exact ⟨by simp [P, hi]; rfl, congrArg (Prod.mk middle) hπ,
    (outgoing π x y _).mpr (.inl rfl)⟩

def endpoint (v : Vertex n) : Prop :=
  ¬ (P π (S π x y v) = v ↔ S π x y (P π v) = v)

theorem uniqueOther (hπ : π blank = blank) (v : Vertex n) (hv : v ≠ (start, blank)) :
    endpoint π x y v ↔
      v = (if x = y then (red, π (x,y)) else (middle, blank)) := by
  have hS := (source π x y hπ).2.1
  have hM : S π x y (middle, blank) = (red, π (x,y)) := by
    have clean (w : Word n) : erase zeroWord w = w := by funext i; simp [erase, zeroWord]
    simp [S, blank, clean]
  have incoming : S π x y (P π v) = v ↔
      v = (middle, blank) ∨ (x = y ∧ v = (red, π (x,y))) := by
    constructor
    · intro h
      have h' : P π (S π x y (P π v)) = P π v := congrArg (P π) h
      rcases (outgoing π x y _).mp h' with hs | ⟨he,ha⟩
      · rw [hs,hS] at h
        exact .inl h.symm
      · rw [ha,hM] at h
        exact .inr ⟨he,h.symm⟩
    · rintro (rfl | ⟨he,rfl⟩)
      · rw [← hS, (source π x y hπ).2.2]
      · have o := (outgoing π x y (middle, blank)).mpr (.inr ⟨he,rfl⟩)
        rw [← hM, o]
  rw [endpoint, outgoing, incoming]
  by_cases he : x = y
  · by_cases hm : v = (middle, blank)
    · simp [hm, he]
    · simp [he,hv,hm]
  · simp [he,hv]

#print axioms guards
#print axioms outgoing
#print axioms source
#print axioms uniqueOther
end MatchedEndpoint
